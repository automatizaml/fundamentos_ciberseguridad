import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock
from cryptography.exceptions import InvalidTag
from app.archive_tiers import Archive,ArchiveError,build,unpack,filename
from app.archive_bench import synthetic_rows,run
from app.archive_acceptance import sqlite_fixture
from app.staging import Stage,Hold
from app.crypto import canonical
from app.siem import event_material,proof
from types import SimpleNamespace
import zlib

A="a"*64;K="b"*64;T="lab-a"

class ArchiveContracts(unittest.TestCase):
    def setUp(self):
        self.work=tempfile.TemporaryDirectory();self.addCleanup(self.work.cleanup)
        self.root=Path(self.work.name);self.warm=self.root/"warm"
    def create(self,n=1001):
        anchor=build(self.warm,T,"synthetic_storage",synthetic_rows(T,n,A),A,K,n,n)
        return anchor,Archive(self.warm,anchor,T,A,K)
    def test_verify_and_search_boundary(self):
        _,a=self.create();v=a.verify()
        self.assertEqual((v["verified_rows"],v["segments"]),(1001,2))
        q=a.search(999,1001,2)
        self.assertEqual([x["event_no"] for x in q["events"]],[999,1000])
        self.assertEqual(q["next_first"],1001)
        self.assertEqual(a.search(1001,1001)["segments_read"],1)
        self.assertEqual(a.search(1002,1002)["events"],[])
    def test_cold_copy_exact_and_exclusive(self):
        anchor,a=self.create(6);cold=self.root/"cold"
        self.assertEqual(a.cold_copy(cold)["verified_rows"],6)
        self.assertEqual(a.search(1,6),Archive(cold,anchor,T,A,K).search(1,6))
        self.assertEqual((self.warm/"manifest.enc").read_bytes(),(cold/"manifest.enc").read_bytes())
        with self.assertRaises(FileExistsError):a.cold_copy(cold)
    def test_cross_tenant_and_same_key_rejected(self):
        anchor,_=self.create(1)
        with self.assertRaises(ArchiveError):Archive(self.warm,anchor,"lab-b",A,K)
        with self.assertRaises(ArchiveError):Archive(self.warm,anchor,T,A,A)
    def test_wrong_archive_or_audit_key(self):
        anchor,_=self.create(1)
        with self.assertRaises(InvalidTag):Archive(self.warm,anchor,T,A,"c"*64).verify()
        with self.assertRaises(ArchiveError):Archive(self.warm,anchor,T,"c"*64,K).verify()
    def test_tampered_segment_and_selective_query(self):
        _,a=self.create();p=self.warm/filename(2);b=p.read_bytes();p.write_bytes(b[:-1]+bytes([b[-1]^1]))
        self.assertEqual(a.search(1,1)["segments_read"],1) # no claim about other chunk
        with self.assertRaises(ArchiveError):a.search(1001,1001)
        with self.assertRaises(ArchiveError):a.verify()
    def test_manifest_anchor_rejects_mutation(self):
        _,a=self.create(1);p=self.warm/"manifest.enc";b=p.read_bytes();p.write_bytes(b[:-1]+bytes([b[-1]^1]))
        with self.assertRaises(ArchiveError):a.verify()
    def test_missing_and_extra_segment(self):
        _,a=self.create();extra=self.warm/"untracked.enc";extra.touch(mode=0o600)
        with self.assertRaises(ArchiveError):a.verify()
        extra.unlink();(self.warm/filename(2)).unlink()
        with self.assertRaises(ArchiveError):a.verify()
    def test_symlink_hardlink_and_perms(self):
        _,a=self.create(1);p=self.warm/filename(1);orig=self.root/"other";p.rename(orig);p.symlink_to(orig)
        with self.assertRaises(OSError):a.verify()
        p.unlink();os.link(orig,p)
        with self.assertRaises(ArchiveError):a.verify()
        orig.unlink();p.chmod(0o644)
        with self.assertRaises(ArchiveError):a.verify()
    def test_directory_privacy(self):
        _,a=self.create(1);self.warm.chmod(0o755)
        with self.assertRaises(Exception):a.verify()
    def test_invalid_row_tag_and_no_manifest(self):
        rows=list(synthetic_rows(T,2,A));rows[1]["count"]=2
        with self.assertRaises(ArchiveError):build(self.warm,T,"synthetic_storage",rows,A,K,2,2)
        self.assertFalse((self.warm/"manifest.enc").exists())
    def test_duplicate_order_row_count_and_scope(self):
        rows=list(synthetic_rows(T,2,A))
        with self.assertRaises(ArchiveError):build(self.warm,T,"synthetic_storage",rows[::-1],A,K,2,2)
        with self.assertRaises(ArchiveError):build(self.root/"count",T,"synthetic_storage",rows,A,K,3,3)
        with self.assertRaises(ArchiveError):build(self.root/"cross","lab-b","synthetic_storage",rows,A,K,2,2)
    def test_catalog_contract_even_with_valid_mac(self):
        row=next(synthetic_rows(T,1,A));row["source"]="random"
        row["tag"]=proof(SimpleNamespace(keys={"audit":A}),T,"event",event_material(row))
        with self.assertRaises(ArchiveError):build(self.warm,T,"synthetic_storage",[row],A,K,1,1)
    def test_decompression_bound_and_trailing_data(self):
        compressed=zlib.compress(b"x"*50)
        self.assertEqual(unpack(compressed,50),b"x"*50)
        for blob,n in ((compressed,49),(compressed,51),(compressed+b"extra",50)):
            with self.assertRaises(ArchiveError):unpack(blob,n)
    def test_search_limits(self):
        _,a=self.create(1)
        for first,last,limit in ((0,1,50),(2,1,1),(1,1,51),(True,2,1)):
            with self.assertRaises(ArchiveError):a.search(first,last,limit)
    def test_stage_rejects_used_fixture(self):
        s=MagicMock(spec=Stage);s.marker={"native":True,"restore":False}
        with self.assertRaises(Hold):Stage.archive(s)
        s.save.assert_not_called()
    def test_real_archive_fixture(self):
        r=sqlite_fixture();self.assertEqual(r["rows_exact"],48);self.assertEqual(r["cold_verified_rows"],48)
        self.assertTrue(r["original_hot_unchanged"]);self.assertEqual(r["cross_tenant_rejected"],2)
    def test_bench_smoke(self):
        r=run("smoke")
        self.assertEqual((r["verified_rows"],r["cold_verified_rows"]),(2000,2000))
        self.assertEqual(r["scope"],"offline_synthetic_archive_not_siem_ingestion")
