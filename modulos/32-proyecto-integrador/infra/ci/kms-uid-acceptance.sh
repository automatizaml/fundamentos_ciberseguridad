#!/usr/bin/env bash
# Disposable GitHub-hosted Linux VM ONLY. Provision OS identities as setup;
# broker and clients themselves always run non-root. No cloud/service secrets.
set -euo pipefail
test "${GITHUB_ACTIONS:-}" = true
test "${RUNNER_OS:-}" = Linux
test "${LAB32_DISPOSABLE_UID_FIXTURE:-}" = 1
test "$(id -u)" -ne 0

fixture="$(mktemp -d /tmp/lab32-kms.XXXXXX)"
group="lab32kmstest"
custodian="lab32kmscust"
reader="lab32kmsread"
writer="lab32kmswrite"
observer="lab32kmsdeny"
created_group=0
created_users=()
broker_pid=""
cleanup() {
    set +e
    if test -n "$broker_pid"; then
        kill "$broker_pid" 2>/dev/null
        wait "$broker_pid" 2>/dev/null
    fi
    for user in "${created_users[@]}"; do sudo -n userdel "$user"; done
    if test "$created_group" = 1; then sudo -n groupdel "$group"; fi
    sudo -n rm -rf -- "$fixture"
}
trap cleanup EXIT
# Never change pre-existing users/groups.
if getent group "$group" >/dev/null; then exit 1; fi
for user in "$custodian" "$reader" "$writer" "$observer"; do
    if getent passwd "$user" >/dev/null; then exit 1; fi
done
sudo -n groupadd "$group"; created_group=1
for user in "$custodian" "$reader" "$writer" "$observer"; do
    sudo -n useradd --no-create-home --shell /usr/sbin/nologin --gid "$group" "$user"
    created_users+=("$user")
done
chmod 0755 "$fixture"
mkdir "$fixture/code"
cp -a app "$fixture/code/"
python3 -m venv "$fixture/venv"
"$fixture/venv/bin/python" -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
"$fixture/venv/bin/python" -m pip install -r requirements-test.txt
sudo -n install -d -m 0700 -o "$custodian" -g "$group" "$fixture/keys"
sudo -n install -d -m 2750 -o "$custodian" -g "$group" "$fixture/socket"
cd "$fixture"
run_as() {
    local user="$1"; shift
    sudo -n -u "$user" -- env PYTHONPATH="$fixture/code" PYTHONDONTWRITEBYTECODE=1 "$fixture/venv/bin/python" "$@"
}

# Generate and rotate history keys inside the custodian UID. Only public pin
# metadata is returned to the orchestrator, never raw key bytes.
run_as "$custodian" - "$fixture/keys" "$fixture/socket" > "$fixture/config.json" <<'PY'
import os, secrets, sys
from pathlib import Path
from app.crypto import write_private, canonical
from app.history_keys import read_key, append_key, metadata
root=Path(sys.argv[1])
write_private(root/"history.key", secrets.token_hex(32).encode())
schedule=append_key(root,read_key(root))
sys.stdout.buffer.write(canonical({"version":1,"socket_dir":sys.argv[2],
    "server_uid":os.getuid(),**metadata(schedule)}))
PY
chmod 0644 "$fixture/config.json"
# Positive isolation checks at filesystem boundary (both app roles).
for user in "$reader" "$writer" "$observer"; do
    sudo -n -u "$user" -- test ! -r "$fixture/keys/history.key"
    sudo -n -u "$user" -- test ! -r "$fixture/keys/history.keys.01.json"
done
# Use timeout so a failed parent/runner cannot leave an indefinite custodian.
timeout --kill-after=5s 90s sudo -n -u "$custodian" -- env PYTHONPATH="$fixture/code" PYTHONDONTWRITEBYTECODE=1 \
    "$fixture/venv/bin/python" -m app.history_kms --authorized-disposable-linux-vm serve \
    --keys-dir "$fixture/keys" --socket-dir "$fixture/socket" \
    --reader-uid "$(id -u "$reader")" --writer-uid "$(id -u "$writer")" > "$fixture/broker.log" 2>&1 &
broker_pid=$!
for _ in $(seq 1 40); do
    if sudo -n -u "$reader" -- test -S "$fixture/socket/history-kms.sock"; then break; fi
    sleep .25
done
if ! sudo -n -u "$reader" -- test -S "$fixture/socket/history-kms.sock"; then
    echo "KMS_FIXTURE_SOCKET_NOT_READY"
    cat "$fixture/broker.log"
    exit 1
fi
echo "CUSTODIAN_SOCKET_READY"

run_as "$writer" - "$fixture/config.json" > "$fixture/ciphertext" <<'PY'
import sys,json
from pathlib import Path
from app.history_kms import RemoteSchedule,b64
from app.history_keys import encrypt_history,decrypt_history,generation
remote=RemoteSchedule.from_config(json.loads(Path(sys.argv[1]).read_text()))
purpose="lab32/history/v1/lab-a/"+"1"*64
blob=encrypt_history(remote,purpose,b"synthetic uid-isolation fixture")
assert generation(blob)==1 and decrypt_history(remote,purpose,blob)==b"synthetic uid-isolation fixture"
sys.stdout.write(b64(blob))
PY
chmod 0644 "$fixture/ciphertext"
run_as "$reader" - "$fixture/config.json" "$fixture/ciphertext" <<'PY'
import sys,json
from pathlib import Path
from app.history_kms import RemoteSchedule,decode
from app.history_keys import encrypt_history,decrypt_history
from app.archive_tiers import ArchiveError
remote=RemoteSchedule.from_config(json.loads(Path(sys.argv[1]).read_text()))
purpose="lab32/history/v1/lab-a/"+"1"*64
assert decrypt_history(remote,purpose,decode(Path(sys.argv[2]).read_text()))==b"synthetic uid-isolation fixture"
try: encrypt_history(remote,purpose,b"must fail")
except ArchiveError: pass
else: raise AssertionError("reader encrypted")
print("READER_READ_ONLY_PASS")
PY
# The observer has socket filesystem access via the shared group yet is
# explicitly denied by the server's SO_PEERCRED policy.
sudo -n -u "$observer" -- test -w "$fixture/socket/history-kms.sock"
run_as "$observer" - "$fixture/config.json" <<'PY'
import sys,json
from pathlib import Path
from app.history_kms import RemoteSchedule
from app.archive_tiers import ArchiveError
try: RemoteSchedule.from_config(json.loads(Path(sys.argv[1]).read_text()))
except ArchiveError: print("UNAUTHORIZED_UID_DENIED")
else: raise AssertionError("observer obtained metadata")
PY
echo "UID_ISOLATION_PASS: custody keys not readable by app UIDs, writer encrypt/decrypt, reader decrypt only, unlisted socket peer denied"
