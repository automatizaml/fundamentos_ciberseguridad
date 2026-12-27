#!/usr/bin/env bash
# Solo contenedor PostgreSQL 17 efímero, --network none, usuario postgres.
# No acepta paths, conexiones ni comandos arbitrarios; nunca usa PGDATA externo.
set -Eeuo pipefail
umask 077
[[ "$#" == 1 && "$1" == "--authorized-disposable-container" && "$(id -u)" -ne 0 && "$(id -un)" == postgres ]] || exit 2
[[ "$(postgres --version)" =~ PostgreSQL\)\ 17\. ]] || exit 2
root="$(mktemp -d /tmp/lab32-pitr.XXXXXXXX)"
source_dir="$root/source"
candidate="$root/candidate"
archive="$root/wal"
socket="$root/socket"
mkdir -m 700 "$archive" "$socket"
cleanup() {
  if [[ -f "$candidate/postmaster.pid" ]]; then pg_ctl -D "$candidate" -m fast -w stop >/dev/null 2>&1 || true; fi
  if [[ -f "$source_dir/postmaster.pid" ]]; then pg_ctl -D "$source_dir" -m fast -w stop >/dev/null 2>&1 || true; fi
}
trap cleanup EXIT
# Only Unix socket within a 0700 directory; no TCP listener.
initdb -D "$source_dir" -A trust --no-locale --encoding=UTF8 >/dev/null
cat >> "$source_dir/postgresql.conf" <<EOF
listen_addresses = ''
unix_socket_directories = '$socket'
port = 55499
wal_level = replica
archive_mode = on
archive_command = 'test -f "$archive/%f" && cmp -s "%p" "$archive/%f" || (test ! -e "$archive/%f" && cp "%p" "$archive/%f.tmp" && mv "$archive/%f.tmp" "$archive/%f")'
max_wal_senders = 3
hot_standby = on
EOF
pg_ctl -D "$source_dir" -l "$root/source.log" -w -t 45 start >/dev/null
sql() { psql -X -h "$socket" -p 55499 -U postgres -d postgres -v ON_ERROR_STOP=1 -At "$@"; }
restored() { psql -X -h "$socket" -p 55500 -U postgres -d postgres -v ON_ERROR_STOP=1 -At "$@"; }
sql -c "CREATE TABLE fixture_evidence(id integer PRIMARY KEY, payload text NOT NULL); INSERT INTO fixture_evidence SELECT i,'synthetic-before-'||i FROM generate_series(1,1000) AS i;" >/dev/null
pg_basebackup -h "$socket" -p 55499 -U postgres -D "$candidate" -X stream -c fast --manifest-checksums=SHA256
pg_verifybackup "$candidate" >/dev/null
sql -c "INSERT INTO fixture_evidence SELECT i,'synthetic-in-target-'||i FROM generate_series(1001,1100) AS i;" >/dev/null
expected="$(sql -c "SELECT id||':'||payload FROM fixture_evidence ORDER BY id" | sha256sum | cut -d' ' -f1)"
target_segment="$(sql -c "SELECT pg_walfile_name(pg_create_restore_point('lab32_good'))")"
[[ "$target_segment" =~ ^[0-9A-F]{24}$ ]] || exit 3
sql -c "INSERT INTO fixture_evidence SELECT i,'synthetic-after-target-'||i FROM generate_series(1101,1199) AS i;" >/dev/null
[[ "$(sql -c 'SELECT count(*) FROM fixture_evidence')" == 1199 ]]
sql -c 'SELECT pg_switch_wal()' >/dev/null
for _ in $(seq 1 40); do
  [[ -f "$archive/$target_segment" ]] && break
  sleep 1
done
[[ -s "$archive/$target_segment" ]]
pg_ctl -D "$source_dir" -m fast -w -t 45 stop >/dev/null
# Never overwrite the source. The candidate is held in recovery pause, not promoted.
cat >> "$candidate/postgresql.conf" <<EOF
port = 55500
archive_mode = off
restore_command = 'cp "$archive/%f" "%p"'
recovery_target_name = 'lab32_good'
recovery_target_action = 'pause'
hot_standby = on
EOF
touch "$candidate/recovery.signal"
start="$(date +%s%3N)"
pg_ctl -D "$candidate" -l "$root/candidate.log" -w -t 45 start >/dev/null
for _ in $(seq 1 45); do
  if [[ "$(restored -c "SELECT pg_get_wal_replay_pause_state()" 2>/dev/null || true)" == paused ]]; then break; fi
  sleep 1
done
[[ "$(restored -c "SELECT pg_get_wal_replay_pause_state()")" == paused ]]
[[ "$(restored -c 'SELECT pg_is_in_recovery()')" == t ]]
[[ "$(restored -c 'SELECT count(*) FROM fixture_evidence')" == 1100 ]]
[[ "$(restored -c 'SELECT count(*) FROM fixture_evidence WHERE id>1100')" == 0 ]]
actual="$(restored -c "SELECT id||':'||payload FROM fixture_evidence ORDER BY id" | sha256sum | cut -d' ' -f1)"
[[ "$expected" == "$actual" ]]
# SQL writer must be rejected while candidate is quarantined/read-only.
if restored -c "INSERT INTO fixture_evidence VALUES(2000,'must-not-write')" >/dev/null 2>&1; then exit 4; fi
end="$(date +%s%3N)"
printf '{"scope":"isolated_pg17_physical_backup_named_target","base_backup_manifest_verified":true,"target_wal_archived":true,"source_rows":1199,"restored_rows":1100,"post_target_excluded":99,"whole_row_digest_equal":true,"in_recovery_paused":true,"write_rejected":true,"promotion":false,"restore_validation_ms":%s}\n' "$((end-start))"
