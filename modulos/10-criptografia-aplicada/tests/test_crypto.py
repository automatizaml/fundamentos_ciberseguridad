"""Regresión local, vectores públicos y controles negativos. No certificación."""
import sys,unittest,hashlib,hmac,io
from pathlib import Path
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'codigo'))
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.keywrap import InvalidUnwrap
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
import sha_traza as sh,integridad as it,mac as ma,aes_ronda as ar,modos as mo
import gcm_campo as gc,chacha_traza as ch,aead as ae,nonce as no,kdf as kd,passwords as pw
import hibrido_rsa as hr,intercambio as ix,envelope as en

def flip(b):return bytes([b[0]^1])+b[1:]

class Hash(unittest.TestCase):
    def test_abc(self):self.assertEqual(sh.trace(b'abc')[0].hex(),'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')
    def test_empty(self):self.assertEqual(sh.trace(b'')[0],hashlib.sha256(b'').digest())
    def test_lengths(self):
        for n in range(56):
            b=bytes(range(n));self.assertEqual(sh.trace(b)[0],hashlib.sha256(b).digest())
    def test_pad(self):
        b=sh.padding(b'abc');self.assertEqual((len(b),b[:4],b[-8:]),(64,b'abc\x80',bytes(7)+b'\x18'))
    def test_words(self):self.assertEqual((sh.schedule(b'abc')[0],sh.schedule(b'abc')[15],len(sh.schedule(b'abc'))),(0x61626380,24,64))
    def test_round(self):self.assertEqual(sh.trace(b'abc')[1][0][0],0x5d6aebcd)
    def test_reject_56(self):
        with self.assertRaises(ValueError):sh.padding(bytes(56))
    def test_reject_text(self):
        with self.assertRaises(ValueError):sh.padding('abc')

class Integrity(unittest.TestCase):
    def test_stream(self):self.assertEqual(it.digest_stream(io.BytesIO(b'abc')),(3,hashlib.sha256(b'abc').hexdigest()))
    def test_blocks(self):
        for b in (1,3,7,4096):
            self.assertEqual(it.digest_stream(io.BytesIO(b'abc'*10),b),(30,hashlib.sha256(b'abc'*10).hexdigest()))
    def test_same(self):self.assertEqual(it.verify(it.manifest({'A':b'1'}),{'A':b'1'}),[])
    def test_changed(self):self.assertEqual(it.verify(it.manifest({'A':b'1'}),{'A':b'2'}),['A'])
    def test_added(self):self.assertEqual(it.verify(it.manifest({}),{'A':b'2'}),['A'])
    def test_deleted(self):self.assertEqual(it.verify(it.manifest({'A':b'1'}),{}),['A'])
    def test_rename(self):self.assertEqual(it.verify(it.manifest({'A':b'1'}),{'B':b'1'}),['A','B'])
    def test_path(self):
        with self.assertRaises(ValueError):it.manifest({'../x':b'1'})
    def test_block(self):
        with self.assertRaises(ValueError):it.digest_stream(io.BytesIO(b'a'),0)
    def test_limit(self):
        with self.assertRaises(ValueError):it.digest_stream(io.BytesIO(bytes(2**20+1)))

class Mac(unittest.TestCase):
    def setUp(self):
        self.k=bytes(range(32));self.e=ma.Event(b'A',b'1',1000,b'demo');self.tag=ma.tag(self.k,self.e)
    def test_rfc(self):self.assertEqual(ma.formula(b'\x0b'*20,b'Hi There').hex(),'b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7')
    def test_key_sizes(self):
        for n in (0,1,32,64,65,128):
            k=bytes(n);self.assertEqual(ma.formula(k,b'm'),hmac.digest(k,b'm','sha256'))
    def test_framing(self):self.assertNotEqual(ma.frame(b'ab',b'c'),ma.frame(b'a',b'bc'))
    def test_empty_field(self):self.assertNotEqual(ma.frame(b''),ma.frame())
    def test_long_field(self):
        with self.assertRaises(ValueError):ma.frame(bytes(4097))
    def test_valid(self):self.assertTrue(ma.Receiver(self.k,b'A').accept(self.e,self.tag,1000))
    def test_tamper(self):self.assertFalse(ma.Receiver(self.k,b'A').accept(replace(self.e,payload=b'other'),self.tag,1000))
    def test_wrong_tenant(self):self.assertFalse(ma.Receiver(self.k,b'B').accept(self.e,self.tag,1000))
    def test_wrong_key(self):self.assertFalse(ma.Receiver(bytes(32),b'A').accept(self.e,self.tag,1000))
    def test_tag_size(self):self.assertFalse(ma.Receiver(self.k,b'A').accept(self.e,self.tag[:16],1000))
    def test_replay(self):
        r=ma.Receiver(self.k,b'A');self.assertTrue(r.accept(self.e,self.tag,1000));self.assertFalse(r.accept(self.e,self.tag,1001))
    def test_expired(self):self.assertFalse(ma.Receiver(self.k,b'A').accept(self.e,self.tag,1061))
    def test_future(self):self.assertFalse(ma.Receiver(self.k,b'A').accept(self.e,self.tag,939))
    def test_bad_not_consumed(self):
        r=ma.Receiver(self.k,b'A');self.assertFalse(r.accept(self.e,flip(self.tag),1000));self.assertTrue(r.accept(self.e,self.tag,1000))

class AES(unittest.TestCase):
    def test_gf(self):self.assertEqual(ar.gf_mul(0x57,0x83),0xc1)
    def test_sbox(self):self.assertEqual((ar.sbox(0),ar.sbox(0x53)),(0x63,0xed))
    def test_permutation(self):self.assertEqual(len({ar.sbox(x) for x in range(256)}),256)
    def test_start(self):self.assertEqual(ar.trace()[0].hex(),'00102030405060708090a0b0c0d0e0f0')
    def test_sub(self):self.assertEqual(ar.trace()[1].hex(),'63cab7040953d051cd60e0e7ba70e18c')
    def test_shift(self):self.assertEqual(ar.trace()[2].hex(),'6353e08c0960e104cd70b751bacad0e7')
    def test_mix(self):self.assertEqual(ar.trace()[3].hex(),'5f72641557f5bc92f7be3b291db9f91a')
    def test_key(self):self.assertEqual(ar.trace()[4].hex(),'d6aa74fdd2af72fadaa678f1d6ab76fe')
    def test_round(self):self.assertEqual(ar.trace()[5].hex(),'89d810e8855ace682d1843d8cb128fe4')
    def test_mix_zero(self):self.assertEqual(ar.mix(bytes(16)),bytes(16))
    def test_bad_state(self):
        with self.assertRaises(ValueError):ar.shift(bytes(15))
    def test_bad_key(self):
        with self.assertRaises(ValueError):ar.first_key(bytes(15))

class Modes(unittest.TestCase):
    def test_ecb(self):self.assertEqual(mo.demo()['ECB'],[True]*3)
    def test_cbc(self):self.assertEqual(mo.demo()['CBC'],[True,False,False])
    def test_ctr(self):self.assertEqual(mo.demo()['CTR'],[True,False,False])
    def test_padding_empty(self):self.assertEqual(mo.padding_demo(0),bytes([16])*16)
    def test_padding_aligned(self):self.assertEqual(mo.padding_demo(16)[16:],bytes([16])*16)
    def test_padding_15(self):self.assertEqual(mo.padding_demo(15)[-1],1)
    def test_padding_bound(self):
        with self.assertRaises(ValueError):mo.padding_demo(65)

class GHASH(unittest.TestCase):
    def test_zero(self):self.assertEqual(gc.mul(0,123),0)
    def test_one(self):self.assertEqual(gc.mul(1<<127,123),123)
    def test_commutes(self):self.assertEqual(gc.mul(123,987),gc.mul(987,123))
    def test_distributes(self):self.assertEqual(gc.mul(123,987^99),gc.mul(123,987)^gc.mul(123,99))
    def test_vector(self):self.assertEqual(gc.vector(),('f38cbb1ad69223dcc3457ae5b6b0f885','ab6e47d42cec13bdf53a67b21257bddf'))
    def test_library(self):self.assertEqual(AESGCM(bytes(16)).encrypt(bytes(12),bytes(16),b'')[-16:].hex(),gc.vector()[1])
    def test_empty(self):self.assertEqual(gc.ghash(123,b'',b''),0)
    def test_bound(self):
        with self.assertRaises(ValueError):gc.mul(2**128,1)

class ChaCha(unittest.TestCase):
    def test_quarter(self):self.assertEqual(ch.quarter(0x11111111,0x01020304,0x9b8d6f43,0x01234567),(0xea2a92f4,0xcb1cf8ce,0x4581472e,0x5881c4bb))
    def test_zero(self):self.assertEqual(ch.quarter(0,0,0,0),(0,0,0,0))
    def test_word_size(self):self.assertTrue(all(0<=x<2**32 for x in ch.quarter(*([2**32-1]*4))))
    def test_poly(self):self.assertEqual(ch.poly_demo(),'a8061dc1305136c6c22b8baf0c0127a9')

class AEAD(unittest.TestCase):
    def setUp(self):
        self.msg=b'ficticio'
        self.samples=[ae.seal_once(a,b'A',b'D',self.msg) for a in ('AES256GCM','CHACHA20POLY1305')]
    def test_success(self):
        for key,r in self.samples:self.assertEqual(ae.open_record(key,r,b'A',b'D'),self.msg)
    def test_length(self):
        for key,r in self.samples:self.assertEqual(len(r.ciphertext),len(self.msg)+16)
    def test_nonce_len(self):
        for key,r in self.samples:self.assertEqual(len(r.nonce),12)
    def test_wrong_key(self):
        for key,r in self.samples:
            with self.assertRaises(InvalidTag):ae.open_record(flip(key),r,b'A',b'D')
    def test_tamper_body(self):
        for key,r in self.samples:
            with self.assertRaises(InvalidTag):ae.open_record(key,replace(r,ciphertext=flip(r.ciphertext)),b'A',b'D')
    def test_tamper_tag(self):
        for key,r in self.samples:
            with self.assertRaises(InvalidTag):ae.open_record(key,replace(r,ciphertext=r.ciphertext[:-1]+flip(r.ciphertext[-1:])),b'A',b'D')
    def test_wrong_nonce(self):
        for key,r in self.samples:
            with self.assertRaises(InvalidTag):ae.open_record(key,replace(r,nonce=flip(r.nonce)),b'A',b'D')
    def test_wrong_tenant(self):
        for key,r in self.samples:
            with self.assertRaises(InvalidTag):ae.open_record(key,r,b'B',b'D')
    def test_wrong_document(self):
        for key,r in self.samples:
            with self.assertRaises(InvalidTag):ae.open_record(key,r,b'A',b'E')
    def test_unknown_algorithm(self):
        with self.assertRaises(ValueError):ae.primitive('OTHER',bytes(32))
    def test_key_size(self):
        with self.assertRaises(ValueError):ae.primitive('AES256GCM',bytes(16))
    def test_nonce_size(self):
        key,r=self.samples[0]
        with self.assertRaises(ValueError):ae.open_record(key,replace(r,nonce=b''),b'A',b'D')
    def test_empty(self):
        key,r=ae.seal_once('AES256GCM',b'A',b'D',b'');self.assertEqual((len(r.ciphertext),ae.open_record(key,r,b'A',b'D')),(16,b''))
    def test_replay_not_aead(self):
        key,r=self.samples[0];self.assertEqual(ae.open_record(key,r,b'A',b'D'),ae.open_record(key,r,b'A',b'D'))

class Nonce(unittest.TestCase):
    def test_counter(self):
        c=no.Counter(b'PUBLICO1',10);self.assertEqual(len({c.issue() for _ in range(10)}),10)
    def test_limit(self):
        c=no.Counter(b'PUBLICO1',1);c.issue()
        with self.assertRaises(OverflowError):c.issue()
    def test_reset(self):self.assertEqual(no.Counter(b'PUBLICO1').issue(),no.Counter(b'PUBLICO1').issue())
    def test_prefix(self):self.assertNotEqual(no.Counter(b'PUBLICO1').issue(),no.Counter(b'PUBLICO2').issue())
    def test_zero_risk(self):self.assertEqual(no.collision_estimate(1),0)
    def test_estimate(self):self.assertAlmostEqual(no.collision_estimate(10**9),6.3108872354372935e-12,places=20)
    def test_invalid(self):
        with self.assertRaises(ValueError):no.Counter(b'bad')

class KDF(unittest.TestCase):
    def setUp(self):
        self.ikm=b'\x0b'*22;self.s=bytes(range(13));self.info=bytes(range(0xf0,0xfa));self.prk=kd.extract(self.s,self.ikm)
    def test_extract(self):self.assertEqual(self.prk.hex(),'077709362c2e32df0ddc3f0dc47bba6390b6c73bb50f9c3122ec844ad7c2b3e5')
    def test_expand(self):self.assertEqual(kd.expand(self.prk,self.info,42).hex(),'3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865')
    def test_lengths(self):
        for n in (1,31,32,33,42,100,255*32):
            self.assertEqual(kd.expand(self.prk,self.info,n),kd.derive(self.ikm,self.s,self.info,n))
    def test_label(self):
        a,b=kd.labels(self.ikm,self.s,b'A');self.assertNotEqual(a,b)
    def test_tenant(self):self.assertNotEqual(kd.labels(self.ikm,self.s,b'A'),kd.labels(self.ikm,self.s,b'B'))
    def test_salt(self):self.assertNotEqual(kd.extract(self.s,self.ikm),kd.extract(b'other',self.ikm))
    def test_no_salt(self):self.assertEqual(kd.extract(b'',self.ikm),kd.extract(bytes(32),self.ikm))
    def test_too_long(self):
        with self.assertRaises(ValueError):kd.expand(self.prk,b'',8161)
    def test_zero(self):
        with self.assertRaises(ValueError):kd.expand(self.prk,b'',0)

class Password(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.p=b'password ficticia';cls.r=pw.register(cls.p)
    def test_valid(self):self.assertTrue(pw.verify(self.p,self.r))
    def test_wrong(self):self.assertFalse(pw.verify(b'no',self.r))
    def test_salt(self):
        # Prueba usa diferentes sales deterministas, no depende de azar.
        self.assertNotEqual(pw.params(replace(self.r,salt=flip(self.r.salt))).derive(self.p),self.r.digest)
    def test_corrupt_digest(self):self.assertFalse(pw.verify(self.p,replace(self.r,digest=flip(self.r.digest))))
    def test_salt_len(self):
        with self.assertRaises(ValueError):pw.verify(self.p,replace(self.r,salt=b''))
    def test_huge(self):
        with self.assertRaises(ValueError):pw.verify(self.p,replace(self.r,memory_kib=10**12))
    def test_alg(self):
        with self.assertRaises(ValueError):pw.verify(self.p,replace(self.r,algorithm='sha256'))
    def test_upgrade(self):
        n=pw.upgrade(self.p,self.r);self.assertEqual((n.memory_kib,n.iterations),(65536,3));self.assertTrue(pw.verify(self.p,n))
    def test_upgrade_wrong(self):self.assertIsNone(pw.upgrade(b'no',self.r))
    def test_pbkdf(self):self.assertEqual(pw.pbkdf_demo(),32)
    def test_scrypt(self):self.assertEqual(pw.scrypt_demo(),32)
    def test_password_bound(self):
        with self.assertRaises(ValueError):pw.verify(bytes(257),self.r)

class RSA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k=hr.make_key();cls.other=hr.make_key();cls.r=hr.seal(cls.k.public_key(),b'A',b'doc')
    def test_capacity(self):self.assertEqual((hr.capacity(2048),hr.capacity(3072)),(190,318))
    def test_open(self):self.assertEqual(hr.unseal(self.k,b'A',self.r),b'doc')
    def test_wrapped(self):self.assertEqual(len(self.r.wrapped),256)
    def test_tenant(self):
        with self.assertRaises(InvalidTag):hr.unseal(self.k,b'B',self.r)
    def test_wrong_private(self):
        with self.assertRaises(ValueError):hr.unseal(self.other,b'A',self.r)
    def test_wrong_wrap(self):
        with self.assertRaises(ValueError):hr.unseal(self.k,b'A',replace(self.r,wrapped=flip(self.r.wrapped)))
    def test_bad_length(self):
        with self.assertRaises(ValueError):hr.unseal(self.k,b'A',replace(self.r,wrapped=b''))
    def test_wrong_ct(self):
        with self.assertRaises(InvalidTag):hr.unseal(self.k,b'A',replace(self.r,ct=flip(self.r.ct)))

class Exchange(unittest.TestCase):
    def test_demo(self):self.assertEqual(ix.exchange_demo(),(True,True))
    def test_keys(self):
        a,b=X25519PrivateKey.generate(),X25519PrivateKey.generate();c=ix.context(ix.pub(a),ix.pub(b));s=bytes(32)
        self.assertEqual(ix.session(a,ix.pub(b),s,c),ix.session(b,ix.pub(a),s,c))
    def test_order(self):
        a,b=bytes(32),bytes([1])*32
        self.assertNotEqual(ix.context(a,b),ix.context(b,a))
    def test_transcript(self):
        a,b=X25519PrivateKey.generate(),X25519PrivateKey.generate();s=bytes(32)
        self.assertNotEqual(ix.session(a,ix.pub(b),s,b'A'),ix.session(a,ix.pub(b),s,b'B'))
    def test_null(self):
        with self.assertRaises(ValueError):ix.session(X25519PrivateKey.generate(),bytes(32),bytes(32),b'context')
    def test_invalid_pub(self):
        with self.assertRaises(ValueError):ix.context(b'',b'')

class Envelope(unittest.TestCase):
    def setUp(self):self.v=en.Vault();self.e=self.v.seal(b'A',b'D',b'doc')
    def test_open(self):self.assertEqual(self.v.open(self.e,b'A',b'D'),b'doc')
    def test_wrap_size(self):self.assertEqual(len(self.e.wrapped),40)
    def test_wrong_doc(self):
        with self.assertRaises(InvalidTag):self.v.open(self.e,b'A',b'X')
    def test_wrong_tenant(self):
        with self.assertRaises(InvalidTag):self.v.open(self.e,b'B',b'D')
    def test_tamper(self):
        with self.assertRaises(InvalidTag):self.v.open(replace(self.e,ciphertext=flip(self.e.ciphertext)),b'A',b'D')
    def test_wrong_wrap(self):
        with self.assertRaises(InvalidUnwrap):self.v.open(replace(self.e,wrapped=flip(self.e.wrapped)),b'A',b'D')
    def test_invalid_version(self):
        with self.assertRaises(ValueError):self.v.open(replace(self.e,version=2),b'A',b'D')
    def test_missing_key(self):
        with self.assertRaises(ValueError):self.v.open(replace(self.e,kid='v2'),b'A',b'D')
    def test_rotation(self):
        self.v.rotate();self.assertEqual(self.v.seal(b'A',b'K',b'doc').kid,'v2');self.assertEqual(self.v.open(self.e,b'A',b'D'),b'doc')
    def test_rewrap(self):
        self.v.rotate();n=self.v.rewrap(self.e,b'A',b'D');self.assertEqual((n.kid,n.nonce,n.ciphertext),('v2',self.e.nonce,self.e.ciphertext));self.assertEqual(self.v.open(n,b'A',b'D'),b'doc')
    def test_cross_rewrap(self):
        self.v.rotate()
        with self.assertRaises(InvalidTag):self.v.rewrap(self.e,b'B',b'D')
    def test_active_retire(self):
        with self.assertRaises(ValueError):self.v.retire('v1',0)
    def test_nonzero_retire(self):
        self.v.rotate()
        with self.assertRaises(ValueError):self.v.retire('v1',1)
    def test_missing_after_retire(self):
        self.v.rotate();n=self.v.rewrap(self.e,b'A',b'D');self.v.retire('v1',0);self.assertEqual(self.v.open(n,b'A',b'D'),b'doc')
        with self.assertRaises(ValueError):self.v.open(self.e,b'A',b'D')
    def test_second_rotate(self):
        self.v.rotate()
        with self.assertRaises(ValueError):self.v.rotate()


import representacion as re,presupuesto as cap
class Representation(unittest.TestCase):
    def test_sha3(self):self.assertEqual(re.sha_family(b'abc')['sha3_256'],'3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532')
    def test_xof(self):self.assertEqual(re.xof(b'abc',16).hex(),'5881092dd818bf5cf8a3ddb793fbcba7')
    def test_prefix(self):self.assertEqual(re.xof(b'abc',16),re.xof(b'abc',32)[:16])
    def test_unicode_json(self):self.assertEqual(re.canonical_demo(),(True,True,True,True))
    def test_base64(self):self.assertEqual(re.decode64(b'YQ=='),b'a')
    def test_bad_base64(self):
        for s in (b'YQ',b'YQ==\n',b'YR==',b'!!'):
            with self.assertRaises(ValueError):re.decode64(s)
    def test_bound(self):
        with self.assertRaises(ValueError):re.xof(b'',129)

class Capacity(unittest.TestCase):
    def test_bare(self):self.assertEqual(cap.envelope_size(100,False),128)
    def test_wrap(self):self.assertEqual(cap.envelope_size(100),168)
    def test_base64(self):self.assertEqual(cap.envelope_size(100,False,True),172)
    def test_memory(self):self.assertEqual(cap.memory_slots(1024,512,65536),8)
    def test_budget(self):self.assertEqual(cap.seconds_to_budget(1000,10**8),100000)
    def test_kms(self):self.assertEqual(cap.kms_calls(1000,3000,100),4200)
    def test_invalid(self):
        with self.assertRaises(ValueError):cap.memory_slots(2,3,1024)

if __name__=='__main__':unittest.main()
