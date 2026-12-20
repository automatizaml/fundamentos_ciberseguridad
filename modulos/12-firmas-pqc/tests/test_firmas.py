"""Regresión de perfiles locales: pruebas de integridad, confianza, contexto y límites."""
import sys,unittest,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'codigo'))
from dataclasses import replace
from cryptography import x509
from cryptography.x509.oid import ExtendedKeyUsageOID
from cryptography.hazmat.primitives.asymmetric.utils import encode_dss_signature
from aula import MENSAJE,flip,workspace,write,run,cert_bytes
import firmas as f,pss,ecdsa_formato as ec,edwards as ed,canon,jws,pki_firma as pk,cms,cades,pdf_firma as pdf,timestamp as ts,evidencia as ev,flujo,merkle as mk,validacion as va,archivo as ar,pq_firma as pq,pq_kem as kem,hibrido as hy,reticulo as rt,migracion as mi

class Signatures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.keys={a:f.key(a) for a in ('RSA-PSS','ECDSA-P256','Ed25519')}
        cls.sigs={a:f.sign(k,a,MENSAJE) for a,k in cls.keys.items()}
    def test_rsa_length(self):self.assertEqual(len(self.sigs['RSA-PSS']),256)
    def test_ed_length(self):self.assertEqual(len(self.sigs['Ed25519']),64)
    def test_der_length(self):self.assertTrue(8<=len(self.sigs['ECDSA-P256'])<=72)
    def test_unknown(self):
        with self.assertRaises(ValueError):f.key('none')
    def test_bad_type(self):
        with self.assertRaises(ValueError):f.sign(self.keys['Ed25519'],'RSA-PSS',MENSAJE)
    def test_bound(self):
        with self.assertRaises(ValueError):f.sign(self.keys['Ed25519'],'Ed25519',bytes(65537))
    def test_empty_signature(self):self.assertFalse(f.verify(self.keys['Ed25519'].public_key(),'Ed25519',MENSAJE,b''))
    def test_public_vector(self):self.assertEqual(ed.demo(),(True,True,True,False))
def signature_case(alg,case):
    def test(self):
        p=self.keys[alg].public_key();s=self.sigs[alg]
        if case=='correct':self.assertTrue(f.verify(p,alg,MENSAJE,s))
        if case=='message':self.assertFalse(f.verify(p,alg,flip(MENSAJE),s))
        if case=='signature':self.assertFalse(f.verify(p,alg,MENSAJE,flip(s)))
        if case=='key':self.assertFalse(f.verify(f.key(alg).public_key(),alg,MENSAJE,s))
        if case=='algorithm':self.assertFalse(f.verify(p,'none',MENSAJE,s))
    return test
for a in ('RSA-PSS','ECDSA-P256','Ed25519'):
    for c in ('correct','message','signature','key','algorithm'):
        setattr(Signatures,'test_'+a.replace('-','_')+'_'+c,signature_case(a,c))
class PSS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.k=f.key('RSA-PSS');cls.s=f.sign(cls.k,'RSA-PSS',MENSAJE);cls.p=cls.k.public_key()
    def test_structure(self):self.assertTrue(pss.inspect(self.p,MENSAJE,self.s))
    def test_message(self):self.assertFalse(pss.inspect(self.p,flip(MENSAJE),self.s))
    def test_signature(self):self.assertFalse(pss.inspect(self.p,MENSAJE,flip(self.s)))
    def test_size(self):self.assertFalse(pss.inspect(self.p,MENSAJE,self.s[:-1]))
    def test_limit(self):
        with self.assertRaises(ValueError):pss.mgf(b'aula',1025)
    def test_mgf(self):
        from hashlib import sha256
        self.assertEqual(pss.mgf(b'aula',33),sha256(b'aula'+bytes(4)).digest()+sha256(b'aula'+b'\x00\x00\x00\x01').digest()[:1])
class ECDSA(unittest.TestCase):
    def test_roundtrip(self):self.assertEqual(ec.demo()[1:],(64,True,True))
    def test_zero(self):
        with self.assertRaises(ValueError):ec.der(bytes(64))
    def test_n(self):
        with self.assertRaises(ValueError):ec.raw(encode_dss_signature(ec.N,1))
    def test_short(self):
        with self.assertRaises(ValueError):ec.der(bytes(63))
    def test_minimal(self):self.assertEqual(ec.raw(encode_dss_signature(1,1)),(1).to_bytes(32,'big')*2)
    def test_sign_bit(self):self.assertEqual(ec.der(ec.raw(encode_dss_signature(128,128))).hex(),'30080202008002020080')
class Canon(unittest.TestCase):
    def test_order(self):self.assertEqual(canon.canonical({'z':2,'a':1}),b'{"a":1,"z":2}')
    def test_round(self):self.assertEqual(canon.parse(b' { "b" : true } '),{'b':True})
    def test_dup(self):
        with self.assertRaises(ValueError):canon.parse(b'{"a":1,"a":2}')
    def test_frame(self):self.assertNotEqual(canon.frame(b'd',b'ab',b'c'),canon.frame(b'd',b'a',b'bc'))
    def test_domain(self):self.assertNotEqual(canon.frame(b'd',b'a'),canon.frame(b'e',b'a'))
    def test_unicode(self):
        with self.assertRaises(ValueError):canon.canonical({'s':'árbol'})
    def test_nan(self):
        with self.assertRaises(ValueError):canon.parse(b'{"n":NaN}')
    def test_float(self):
        with self.assertRaises(ValueError):canon.canonical(0.1)
    def test_integer(self):
        with self.assertRaises(ValueError):canon.canonical(2**53)
    def test_depth(self):
        x=0
        for _ in range(10):x=[x]
        with self.assertRaises(ValueError):canon.canonical(x)
    def test_bound(self):
        with self.assertRaises(ValueError):canon.parse(bytes(8193))
class JWS(unittest.TestCase):
    def setUp(self):self.k=f.key('Ed25519');self.t=jws.create(self.k,{'id':'A-1','revision':1})
    def check(self,t):return jws.check(self.k.public_key(),t)
    def test_valid(self):self.assertTrue(self.check(self.t))
    def test_other_key(self):self.assertFalse(jws.check(f.key('Ed25519').public_key(),self.t))
    def test_altered_payload(self):
        h,p,s=self.t.split(b'.');self.assertFalse(self.check(h+b'.'+jws.b64(b'{"id":"B-1","revision":1}')+b'.'+s))
    def test_none(self):
        h,p,s=self.t.split(b'.');self.assertFalse(self.check(jws.b64(b'{"alg":"none"}')+b'.'+p+b'.'+s))
    def test_extra_dot(self):self.assertFalse(self.check(self.t+b'.'))
    def test_padding(self):self.assertFalse(self.check(self.t+b'='))
    def test_noncanonical(self):
        with self.assertRaises(ValueError):jws.un64(b'YR')
    def test_b64(self):self.assertEqual(jws.un64(jws.b64(b'abc\x00')),b'abc\x00')
class PKI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.l=pk.build()
    def test_root(self):self.assertTrue(self.l.root.cert.extensions.get_extension_for_class(x509.BasicConstraints).value.ca)
    def test_leaf(self):self.assertFalse(self.l.signer.cert.extensions.get_extension_for_class(x509.BasicConstraints).value.ca)
    def test_cert_signature(self):self.l.signer.cert.verify_directly_issued_by(self.l.root.cert)
    def test_roles(self):self.assertIn(ExtendedKeyUsageOID.EMAIL_PROTECTION,self.l.signer.cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage).value)
    def test_tsa(self):
        e=self.l.tsa.cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage)
        self.assertTrue(e.critical);self.assertEqual(list(e.value),[ExtendedKeyUsageOID.TIME_STAMPING])
    def test_fp(self):self.assertEqual(len(pk.fingerprint(self.l.signer.cert)),64)
    def test_keys_distinct(self):self.assertNotEqual(self.l.signer.cert.public_key().public_numbers(),self.l.tsa.cert.public_key().public_numbers())
class CMS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.l=pk.build();cls.s=cms.sign(cls.l.signer,MENSAJE);cls.a=cms.sign(cls.l.signer,MENSAJE,False)
    def check(self,s,b=MENSAJE,root=None,leaf=None,detached=True):return cms.verify(root or self.l.root.cert,leaf or self.l.signer.cert,s,b,detached)
    def test_detached(self):self.assertTrue(self.check(self.s))
    def test_attached(self):self.assertTrue(self.check(self.a,detached=False))
    def test_wrong_data(self):self.assertFalse(self.check(self.s,flip(MENSAJE)))
    def test_wrong_root(self):self.assertFalse(self.check(self.s,root=pk.build().root.cert))
    def test_wrong_pin(self):self.assertFalse(self.check(self.s,leaf=self.l.tsa.cert))
    def test_wrong_tsa(self):self.assertFalse(self.check(cms.sign(self.l.tsa,MENSAJE),leaf=self.l.tsa.cert))
    def test_bad_der(self):self.assertFalse(self.check(flip(self.s)))
    def test_attached_wrong_data(self):self.assertFalse(self.check(self.a,flip(MENSAJE),detached=False))
class CAdES(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.l=pk.build();cls.s=cades.sign_der(cls.l,MENSAJE)
    def test_valid(self):self.assertTrue(cades.verify_der(self.l,MENSAJE,self.s))
    def test_bad(self):self.assertFalse(cades.verify_der(self.l,flip(MENSAJE),self.s))
    def test_signature(self):self.assertFalse(cades.verify_der(self.l,MENSAJE,flip(self.s)))
    def test_missing_ess(self):self.assertFalse(cades.verify_der(self.l,MENSAJE,cms.sign(self.l.signer,MENSAJE)))
    def test_other_root(self):self.assertFalse(cades.verify_der(pk.build(),MENSAJE,self.s))
class PDF(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.l=pk.build();cls.b=pdf.build_pdf(cls.l);cls.c=pdf.build_pdf(cls.l,'cades')
    def test_cms(self):self.assertTrue(pdf.check(self.l,self.b))
    def test_cades(self):self.assertTrue(pdf.check(self.l,self.c,'cades'))
    def test_profile_mismatch(self):self.assertFalse(pdf.check(self.l,self.c,'cms'))
    def test_change(self):self.assertFalse(pdf.check(self.l,self.b.replace(b'Acta sintetica',b'Acta modificad',1)))
    def test_append(self):self.assertFalse(pdf.check(self.l,self.b+b'\n'))
    def test_gap(self):
        _,br=pdf.template()
        self.assertFalse(pdf.check(self.l,self.b[:br[1]+1]+b'F'+self.b[br[1]+2:]))
    def test_range(self):
        with self.assertRaises(ValueError):pdf.ranges(self.b,(1,2,3,4))
    def test_coverage(self):
        _,br=pdf.template();self.assertEqual(len(pdf.ranges(self.b,br)),len(self.b)-2*pdf.CAP-2)
    def test_der_nonminimal(self):
        with self.assertRaises(ValueError):pdf.der_size(bytes.fromhex('308101'))
    @unittest.skipUnless(shutil.which('pdfsig'),'pdfsig no instalado')
    def test_pdfsig(self):self.assertTrue(pdf.poppler_math(self.b));self.assertTrue(pdf.poppler_math(self.c))
class TSA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ctx=workspace();cls.p=cls.ctx.__enter__();cls.l=pk.build();ts.prepare(cls.p,cls.l)
        write(cls.p/'changed.bin',flip(MENSAJE));write(cls.p/'otherroot.pem',cert_bytes(pk.build().root.cert))
        run(cls.p,'ts','-query','-data','doc.bin','-sha256','-cert','-tspolicy',ts.POLICY,'-out','other.tsq')
    @classmethod
    def tearDownClass(cls):cls.ctx.__exit__(None,None,None)
    def test_req(self):self.assertTrue(ts.verify(self.p,'req.tsq'))
    def test_data(self):self.assertTrue(ts.verify(self.p,'doc.bin'))
    def test_changed(self):self.assertFalse(ts.verify(self.p,'changed.bin'))
    def test_nonce(self):self.assertFalse(ts.verify(self.p,'other.tsq'))
    def test_other_root(self):self.assertFalse(ts.verify(self.p,'req.tsq','otherroot.pem'))
class Evidence(unittest.TestCase):
    def setUp(self):self.k=f.key('Ed25519');self.m=ev.manifest('A','D-001',1,'usuario-A',MENSAJE);self.s=f.sign(self.k,'Ed25519',ev.binding(self.m))
    def ck(self,**kw):
        args=dict(pub=self.k.public_key(),m=self.m,signature=self.s,content=MENSAJE,tenant='A',document='D-001',actor='usuario-A',revision=1)
        return ev.validate(**(args|kw))
    def test_accept(self):self.assertTrue(self.ck())
    def test_document(self):self.assertFalse(self.ck(content=flip(MENSAJE)))
    def test_tenant(self):self.assertFalse(self.ck(tenant='B'))
    def test_revision(self):self.assertFalse(self.ck(revision=2))
    def test_actor(self):self.assertFalse(self.ck(actor='usuario-B'))
    def test_id(self):self.assertFalse(self.ck(document='D-002'))
    def test_consent_change(self):self.assertFalse(self.ck(m=self.m|{'consent_text':'v2'}))
    def test_event_change(self):self.assertFalse(self.ck(m=self.m|{'event':'E-002'}))
class Workflow(unittest.TestCase):
    def setUp(self):self.w=flujo.Workflow('A','D-001',MENSAJE,['usuario-A','usuario-B']);self.d=ev.hashhex(MENSAJE)
    def do(self,actor='usuario-A',tenant='A',revision=1,digest=None,i='I-001'):return self.w.accept(tenant,actor,revision,digest or self.d,i)
    def test_initial(self):self.assertEqual(self.w.status(),'pendiente')
    def test_retry(self):
        self.assertEqual(self.do(),self.do());self.assertEqual(len(self.w.audit),1)
    def test_final(self):
        self.do();self.do('usuario-B');self.assertEqual(self.w.status(),'completo')
    def test_duplicate(self):
        self.do()
        with self.assertRaises(ValueError):self.do(i='other')
    def test_other_tenant(self):
        with self.assertRaises(ValueError):self.do(tenant='B')
    def test_bad_actor(self):
        with self.assertRaises(ValueError):self.do(actor='ajeno')
    def test_old_revision(self):
        self.w.revise(b'new')
        with self.assertRaises(ValueError):self.do()
    def test_revision_after_accept(self):
        self.do()
        with self.assertRaises(ValueError):self.w.revise(b'new')
    def test_digest(self):
        with self.assertRaises(ValueError):self.do(digest='incorrecto')
    def test_threads(self):
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=4) as ex:rs=list(ex.map(lambda _:self.do(),range(8)))
        self.assertEqual(len(set(r.event for r in rs)),1);self.assertEqual(len(self.w.audit),1)
class Merkle(unittest.TestCase):
    def setUp(self):self.x=[b'alta',b'aceptacion',b'cierre'];self.r=mk.root(self.x);self.p=mk.proof(self.x,1)
    def test_proof(self):self.assertTrue(mk.verify(self.x[1],1,3,self.p,self.r))
    def test_bad_leaf(self):self.assertFalse(mk.verify(b'otra',1,3,self.p,self.r))
    def test_bad_index(self):self.assertFalse(mk.verify(self.x[1],0,3,self.p,self.r))
    def test_short(self):self.assertFalse(mk.verify(self.x[1],1,3,self.p[:-1],self.r))
    def test_extra(self):self.assertFalse(mk.verify(self.x[1],1,3,self.p+(bytes(32),),self.r))
    def test_odd(self):self.assertTrue(mk.verify(self.x[2],2,3,mk.proof(self.x,2),self.r))
    def test_size_bound(self):self.assertNotEqual(mk.checkpoint(self.x),mk.checkpoint(self.x+[self.x[-1]]))
    def test_empty(self):
        with self.assertRaises(ValueError):mk.root([])
    def test_domain(self):self.assertNotEqual(mk.leaf(b'a'),mk.node(b'a',b''))
class Policy(unittest.TestCase):
    def test_historical(self):self.assertEqual(va.assess(va.Evidence()),va.Status.VALID)
    def test_revoked_before(self):self.assertEqual(va.assess(va.Evidence(revoked_at=40)),va.Status.INVALID)
    def test_revoked_after(self):self.assertEqual(va.assess(va.Evidence(revoked_at=70)),va.Status.VALID)
    def test_expired_at_sign(self):self.assertEqual(va.assess(va.Evidence(reference=101)),va.Status.INVALID)
    def test_future(self):self.assertEqual(va.assess(va.Evidence(reference=90,now=80)),va.Status.INVALID)
def policycase(field,status):
    def test(self):self.assertEqual(va.assess(replace(va.Evidence(),**{field:False})),status)
    return test
for field in ('integrity','signature','coverage','authorization','algorithm_allowed','trusted_path','time_trusted','revocation_known'):
    setattr(Policy,'test_'+field,policycase(field,va.Status.INVALID if field in ('integrity','signature','coverage','authorization') else va.Status.INDETERMINATE))
class Archive(unittest.TestCase):
    def setUp(self):self.f={'documento.bin':MENSAJE,'informe.json':b'{}'};self.k=f.key('Ed25519');self.a=ar.seal(self.k,self.f)
    def test_valid(self):self.assertTrue(ar.check(self.k.public_key(),self.f,self.a))
    def test_omit(self):self.assertFalse(ar.check(self.k.public_key(),{'documento.bin':MENSAJE},self.a))
    def test_tamper(self):self.assertFalse(ar.check(self.k.public_key(),self.f|{'informe.json':b'changed'},self.a))
    def test_extra(self):self.assertFalse(ar.check(self.k.public_key(),self.f|{'firma.der':b'fake'},self.a))
    def test_key(self):self.assertFalse(ar.check(f.key('Ed25519').public_key(),self.f,self.a))
    def test_file(self):
        with self.assertRaises(ValueError):ar.manifest({'../documento.bin':MENSAJE})
    def test_order(self):self.assertEqual(ar.manifest(self.f),ar.manifest(dict(reversed(list(self.f.items())))))
class PQSign(unittest.TestCase):pass
def pq_case(alg):
    def test(self):self.assertEqual(pq.demo(alg),(pq.ALGS[alg],True,False,False,False))
    return test
for a in pq.ALGS:setattr(PQSign,'test_'+a.replace('-','_'),pq_case(a))
class KEM(unittest.TestCase):pass
def kem_case(alg):
    def test(self):self.assertEqual(kem.demo(alg),(kem.ALGS[alg],32,True,True,True))
    return test
for a in kem.ALGS:setattr(KEM,'test_'+a.replace('-','_'),kem_case(a))
class Hybrid(unittest.TestCase):pass
def hybrid_case(case,want):
    def test(self):self.assertEqual(hy.demo(case),want)
    return test
for c,w in [('valid',(True,True,True)),('classical',(False,True,False)),('pq',(True,False,False)),('wrong-context',(False,False,False)),('missing',(True,False,False)),('wrong-pub',(True,False,False))]:
    setattr(Hybrid,'test_'+c.replace('-','_'),hybrid_case(c,w))
class Ring(unittest.TestCase):
    def test_negacyclic(self):self.assertEqual(rt.mul((0,0,0,1),(0,1,0,0)),(16,0,0,0))
    def test_one(self):self.assertEqual(rt.mul((1,0,0,0),(2,3,4,5)),(2,3,4,5))
    def test_commute(self):self.assertEqual(rt.mul((1,2,3,4),(4,3,2,1)),rt.mul((4,3,2,1),(1,2,3,4)))
    def test_distribute(self):
        a,b,c=(1,2,3,4),(4,3,2,1),(3,3,3,3)
        self.assertEqual(rt.mul(a,rt.add(b,c)),rt.add(rt.mul(a,b),rt.mul(a,c)))
    def test_error4(self):self.assertEqual(rt.error(4),104)
    def test_error10(self):self.assertEqual(rt.error(10),2)
    def test_error11(self):self.assertEqual(rt.error(11),1)
    def test_reject(self):
        with self.assertRaises(ValueError):rt.compress(3329,4)
class Migration(unittest.TestCase):
    def test_budget(self):self.assertEqual(mi.sig_budget('ML-DSA-65',365000,2),2415570000)
    def test_base(self):self.assertEqual(mi.base64_size(3309),4412)
    def test_scenario(self):self.assertEqual(mi.priority(mi.Asset('aula',8,3,12),10),(1,5))
    def test_positive(self):self.assertEqual(mi.priority(mi.Asset('aula',0,1,0),10),(0,0))
    def test_limit(self):
        with self.assertRaises(ValueError):mi.sig_budget('ML-DSA-44',-1)
    def test_unknown(self):
        with self.assertRaises(ValueError):mi.sig_budget('none',1)
import cli
class CLI(unittest.TestCase):pass
def cli_case(which,want):
    def test(self):self.assertEqual(cli.case(which),(True,want))
    return test
for c,(_,w) in cli.CASES.items():setattr(CLI,'test_'+c.replace('-','_'),cli_case(c,w))
if __name__=='__main__':unittest.main()
