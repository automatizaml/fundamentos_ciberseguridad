"""Pruebas de PKI y TLS de aula, sin conexión externa ni modificación de trust stores."""
import ssl,sys,unittest,shutil,ipaddress
from pathlib import Path
from dataclasses import replace
from datetime import timedelta
from cryptography import x509
from cryptography.x509 import ocsp
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.x509.oid import ExtendedKeyUsageOID,ObjectIdentifier
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'codigo'))
import pki as p,der_tlv as d,csr,cadena as ch,nombres as n,revocacion as rv
import tls_bio as tb,tls_records as tr,clienthello as hello,tls_schedule as ks
import mtls,sni_alpn as sa,https_local as hl,acme_model as ac,inventario as inv,openssl_lab as cli

class Fixtures(unittest.TestCase):
    def setUp(self):self.l=p.build()
    def test_root(self):self.assertEqual(self.l.root.cert.subject,self.l.root.cert.issuer)
    def test_signature(self):self.l.server.cert.verify_directly_issued_by(self.l.intermediate.cert)
    def test_root_signature(self):self.l.root.cert.verify_directly_issued_by(self.l.root.cert)
    def test_serial_positive(self):self.assertTrue(0<self.l.server.cert.serial_number<2**159)
    def test_path_len(self):
        self.assertEqual(self.l.root.cert.extensions.get_extension_for_class(x509.BasicConstraints).value.path_length,1)
        self.assertEqual(self.l.intermediate.cert.extensions.get_extension_for_class(x509.BasicConstraints).value.path_length,0)
    def test_leaf_not_ca(self):self.assertFalse(self.l.server.cert.extensions.get_extension_for_class(x509.BasicConstraints).value.ca)
    def test_keyusage(self):self.assertTrue(self.l.intermediate.cert.extensions.get_extension_for_class(x509.KeyUsage).value.key_cert_sign)
    def test_server_eku(self):self.assertIn(ExtendedKeyUsageOID.SERVER_AUTH,self.l.server.cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage).value)
    def test_client_eku(self):self.assertIn(ExtendedKeyUsageOID.CLIENT_AUTH,self.l.client.cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage).value)
    def test_san_dns(self):self.assertEqual(self.l.server.cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value.get_values_for_type(x509.DNSName),[p.HOST])
    def test_san_ip(self):self.assertEqual(self.l.server.cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value.get_values_for_type(x509.IPAddress),[ipaddress.ip_address('127.0.0.1')])
    def test_pem_der(self):self.assertEqual(x509.load_pem_x509_certificate(p.pem(self.l.server.cert)),x509.load_der_x509_certificate(p.der(self.l.server.cert)))
    def test_temp(self):
        with p.files(self.l) as path:
            self.assertTrue((path/'server.key').exists())
            self.assertEqual((path/'server.key').stat().st_mode&0o777,0o600)
            self.assertEqual(len(x509.load_pem_x509_certificates((path/'server-chain.pem').read_bytes())),2)
        self.assertFalse(path.exists())

class DER(unittest.TestCase):
    def test_integer(self):self.assertEqual(d.read(b'\x02\x01\x7f'),d.TLV(2,2,2,3))
    def test_long(self):self.assertEqual(d.read(b'\x04\x81\x80'+bytes(128)).header,3)
    def test_certificate(self):self.assertEqual(tuple(x[0] for x in d.certificate_shape(p.der(p.build().server.cert))),(48,48,3))
    def test_indefinite(self):
        with self.assertRaises(ValueError):d.read(b'\x30\x80\x00\x00')
    def test_nonminimal(self):
        with self.assertRaises(ValueError):d.read(b'\x04\x81\x01\x00')
    def test_zero_length_octet(self):
        with self.assertRaises(ValueError):d.read(b'\x04\x82\x00\x80'+bytes(128))
    def test_trunc(self):
        with self.assertRaises(ValueError):d.read(b'\x30\x03\x00')
    def test_extra(self):
        with self.assertRaises(ValueError):d.certificate_shape(p.der(p.build().server.cert)+b'\0')
    def test_children(self):
        b=b'\x30\x03\x02\x01\x01';self.assertEqual(len(d.children(b,d.read(b))),1)

class CSR(unittest.TestCase):
    def setUp(self):self.l=p.build();self.k=p.key()
    def test_sig(self):self.assertTrue(csr.request(self.k).is_signature_valid)
    def test_public(self):self.assertEqual(csr.approve(csr.request(self.k),self.l).public_key().public_numbers(),self.k.public_key().public_numbers())
    def test_ca(self):
        with self.assertRaises(ValueError):csr.approve(csr.request(self.k,ca_request=True),self.l)
    def test_wrong_name(self):
        with self.assertRaises(ValueError):csr.approve(csr.request(self.k,'other.test'),self.l)
    def test_issued(self):
        cert=csr.approve(csr.request(self.k),self.l)
        self.assertEqual(ch.check(cert,[self.l.intermediate.cert],[self.l.root.cert],self.l.now),3)
    def test_tampered(self):
        b=csr.request(self.k).public_bytes(serialization.Encoding.DER)
        r=x509.load_der_x509_csr(b[:-1]+bytes([b[-1]^1]))
        self.assertFalse(r.is_signature_valid)
        with self.assertRaises(ValueError):csr.approve(r,self.l)

class Chain(unittest.TestCase):
    def setUp(self):self.l=p.build();self.i=[self.l.intermediate.cert];self.r=[self.l.root.cert]
    def ck(self,cert=None,i=None,r=None,name=p.HOST):
        return ch.check(cert or self.l.server.cert,self.i if i is None else i,self.r if r is None else r,self.l.now,name)
    def test_valid(self):self.assertEqual(self.ck(),3)
    def test_no_inter(self):self.assertEqual(self.ck(i=[]),0)
    def test_other_root(self):self.assertEqual(self.ck(r=[p.build().root.cert]),0)
    def test_wrong_host(self):self.assertEqual(self.ck(name='other.test'),0)
    def test_ip_reference(self):self.assertEqual(self.ck(name='127.0.0.1'),3)
    def test_wrong_ip_reference(self):self.assertEqual(self.ck(name='127.0.0.2'),0)
    def test_expired(self):
        self.assertEqual(self.ck(p.issue('expired',self.l.intermediate,self.l.now,dns=p.HOST,before=-2,after=-1).cert),0)
    def test_future(self):
        self.assertEqual(self.ck(p.issue('future',self.l.intermediate,self.l.now,dns=p.HOST,before=1,after=2).cert),0)
    def test_cn_only(self):
        self.assertEqual(self.ck(p.issue(p.HOST,self.l.intermediate,self.l.now).cert),0)
    def test_bad_eku(self):
        c=p.issue('client',self.l.intermediate,self.l.now,dns=p.HOST,client=True).cert;self.assertEqual(self.ck(c),0)
    def test_critical(self):
        e=x509.UnrecognizedExtension(ObjectIdentifier('1.3.6.1.4.1.55555.1'),b'\x05\x00')
        c=p.issue('unknown',self.l.intermediate,self.l.now,dns=p.HOST,extra=e).cert;self.assertEqual(self.ck(c),0)
    def test_pathlength(self):
        t=p.issue('exceso',self.l.intermediate,self.l.now,ca=True,path_length=0)
        leaf=p.issue('server',t,self.l.now,dns=p.HOST).cert
        self.assertEqual(self.ck(leaf,[t.cert,*self.i]),0)
    def test_name_constraints(self):
        ext=x509.NameConstraints(permitted_subtrees=[x509.DNSName('allowed.test')],excluded_subtrees=None)
        ca=p.issue('restriccion',self.l.root,self.l.now,ca=True,path_length=0,extra=ext)
        bad=p.issue('server',ca,self.l.now,dns=p.HOST)
        self.assertEqual(self.ck(bad.cert,[ca.cert]),0)
        good=p.issue('server',ca,self.l.now,dns='api.allowed.test')
        self.assertEqual(self.ck(good.cert,[ca.cert],name='api.allowed.test'),3)

class Names(unittest.TestCase):
    def test_exact(self):self.assertTrue(n.dns_match('Portal.TEST','portal.test'))
    def test_other(self):self.assertFalse(n.dns_match('other.test','portal.test'))
    def test_star(self):self.assertTrue(n.dns_match('a.example.test','*.example.test'))
    def test_two(self):self.assertFalse(n.dns_match('a.b.example.test','*.example.test'))
    def test_apex(self):self.assertFalse(n.dns_match('example.test','*.example.test'))
    def test_partial(self):self.assertFalse(n.dns_match('api.example.test','a*.example.test'))
    def test_unicode(self):self.assertFalse(n.dns_match('café.test','café.test'))
    def test_ip_dns(self):self.assertFalse(n.dns_match('127.0.0.1','127.0.0.1'))
    def test_ip(self):self.assertTrue(n.ip_match('127.0.0.1','127.0.0.1'))
    def test_ipv6(self):self.assertTrue(n.ip_match('::1','0:0:0:0:0:0:0:1'))
    def test_ip_other(self):self.assertFalse(n.ip_match('127.0.0.1','127.0.0.2'))
    def test_badlabel(self):
        with self.assertRaises(ValueError):n.normalize('-a.test')

class Revocation(unittest.TestCase):
    def setUp(self):self.l=p.build();self.c=self.l.server.cert;self.i=self.l.intermediate.cert
    def check(self,crl):return rv.crl_status(self.c,self.i,crl,self.l.now)
    def resp(self,r):return rv.ocsp_status(self.c,self.i,r,self.l.now)
    def test_not_listed(self):self.assertEqual(self.check(rv.crl(self.l)),'no listado')
    def test_revoked(self):self.assertEqual(self.check(rv.crl(self.l,[self.c.serial_number])),'revocado')
    def test_stale_crl(self):self.assertEqual(self.check(rv.crl(self.l,stale=True)),'fuera de vigencia')
    def test_other_crl(self):self.assertEqual(self.check(rv.crl(p.build())),'firma invalida')
    def test_good(self):self.assertEqual(self.resp(rv.response(self.l)),'GOOD')
    def test_revoked_ocsp(self):self.assertEqual(self.resp(rv.response(self.l,ocsp.OCSPCertStatus.REVOKED)),'REVOKED')
    def test_unknown(self):self.assertEqual(self.resp(rv.response(self.l,ocsp.OCSPCertStatus.UNKNOWN)),'UNKNOWN')
    def test_stale_ocsp(self):self.assertEqual(self.resp(rv.response(self.l,stale=True)),'fuera de vigencia')
    def test_other_serial(self):self.assertEqual(rv.ocsp_status(self.l.client.cert,self.i,rv.response(self.l),self.l.now),'CertID distinto')
    def test_unsuccessful(self):
        r=ocsp.OCSPResponseBuilder.build_unsuccessful(ocsp.OCSPResponseStatus.TRY_LATER);self.assertEqual(self.resp(r),'respuesta no exitosa')

class TLS(unittest.TestCase):
    def setUp(self):self.l=p.build()
    def test_13(self):self.assertEqual(tb.demo()[::3],('TLSv1.3',True))
    def test_12(self):self.assertEqual(tb.demo(ssl.TLSVersion.TLSv1_2)[::3],('TLSv1.2',True))
    def test_wrong_name(self):
        with p.files(self.l) as path:
            with self.assertRaises(ssl.SSLCertVerificationError):tb.connect(*tb.contexts(path),'other.test')
    def test_ip(self):
        with p.files(self.l) as path:
            c,_,_,_=tb.connect(*tb.contexts(path),'127.0.0.1');self.assertEqual(c.sslobj.version(),'TLSv1.3')
    def test_wrong_ip(self):
        with p.files(self.l) as path:
            with self.assertRaises(ssl.SSLCertVerificationError):tb.connect(*tb.contexts(path),'127.0.0.2')
    def test_missing_inter(self):
        with p.files(self.l) as path:
            with self.assertRaises(ssl.SSLCertVerificationError):tb.connect(*tb.contexts(path,server_chain=False))
    def test_wrong_root(self):
        with p.files(self.l) as path,p.files(p.build()) as other:
            with self.assertRaises(ssl.SSLCertVerificationError):tb.connect(*tb.contexts(path,trust=other/'root.pem'))
    def test_expired(self):
        bad=p.issue('old',self.l.intermediate,self.l.now,dns=p.HOST,before=-3,after=-1)
        with p.files(self.l,server=bad) as path:
            with self.assertRaises(ssl.SSLCertVerificationError):tb.connect(*tb.contexts(path))
    def test_version(self):
        with p.files(self.l) as path:
            with self.assertRaises(ssl.SSLError):tb.connect(*tb.contexts(path,client_version=ssl.TLSVersion.TLSv1_2))
    def test_cn_no_fallback(self):
        bad=p.issue(p.HOST,self.l.intermediate,self.l.now)
        with p.files(self.l,server=bad) as path:
            with self.assertRaises(ssl.SSLCertVerificationError):tb.connect(*tb.contexts(path))
    def test_data_limit(self):
        with p.files(self.l) as path:
            c,s,_,_=tb.connect(*tb.contexts(path))
            with self.assertRaises(ValueError):tb.exchange(c,s,bytes(4097))

class Records(unittest.TestCase):
    def test_synthetic(self):self.assertEqual(tr.records(bytes.fromhex('160303000101')),[tr.Record(22,'0303',1)])
    def test_short(self):
        with self.assertRaises(ValueError):tr.records(bytes(4))
    def test_trunc(self):
        with self.assertRaises(ValueError):tr.records(bytes.fromhex('1603030002aa'))
    def test_type(self):
        with self.assertRaises(ValueError):tr.records(bytes.fromhex('ff03030000'))
    def test_real(self):
        c,s,a,ok=tr.demo();self.assertEqual(c[0].content_type,22);self.assertEqual(s[0].content_type,22)
        self.assertTrue(ok and any(z.content_type==23 for z in s) and a[0].content_type==23)
    def test_hello(self):
        x=hello.preview();self.assertEqual(x['versions'],('0304',));self.assertEqual(x['legacy_version'],'0303')
        self.assertEqual(x['sni'],(p.HOST,));self.assertIn('h2',x['alpn']);self.assertIn('1301',x['suites'])
    def test_hello_trunc(self):
        with self.assertRaises(ValueError):hello.parse(b'\x16\x03\x03\x00\x20')
    def test_pairs_odd(self):
        with self.assertRaises(ValueError):hello.pairs(b'a')

class Schedule(unittest.TestCase):
    def test_early(self):self.assertEqual(ks.trace()['early'],'33ad0a1c607ec03b09e6cd9893680ce210adf300aa1f2660e1b22e10f170f92a')
    def test_derived(self):self.assertEqual(ks.trace()['derived'],'6f2615a108c702c5678f54fc9dbab69716c076189c48250cebeac3576c3611ba')
    def test_handshake(self):self.assertEqual(ks.trace()['handshake'],'1dc826e93606aa6fdc0aadc12f741b01046aa6b99f691ed221a9f0ca043fbeac')
    def test_client(self):self.assertEqual(ks.trace()['c_hs'],'b3eddb126e067f35a780b3abf45e2d8f3b1a950738f52e9600746a0e27a55a21')
    def test_server(self):self.assertEqual(ks.trace()['s_hs'],'b67b7d690cc16c4e75e54213cb2d37b4e9c912bcded9105d42befd59d391ad38')
    def test_master(self):self.assertEqual(ks.trace()['master'],'18df06843d13a08bf2a449844c5f8a478001bc4d4c627984d5a41da8d0402919')
    def test_finished(self):self.assertEqual(ks.trace()['server_finished_key'],'008d3b66f816ea559f96b537e885c31fc068bf492c652f01f288a1d8cdc19fc8')
    def test_label(self):self.assertEqual(ks.label(b'finished',b'',32).hex(),'00200e746c7331332066696e697368656400')
    def test_nonce(self):self.assertEqual(ks.nonce(bytes(12),1),bytes(11)+b'\x01')
    def test_nonce_limit(self):
        with self.assertRaises(ValueError):ks.nonce(bytes(12),2**64)
    def test_label_bound(self):
        with self.assertRaises(ValueError):ks.label(b'key',bytes(256),32)

class Mutual(unittest.TestCase):
    def test_allowed(self):self.assertTrue(mtls.run())
    def test_tenant(self):self.assertFalse(mtls.run('B'))
    def test_operation(self):self.assertFalse(mtls.run('A','delete'))
    def test_wrong_identity(self):self.assertFalse(mtls.run(client_identity='spiffe://curso.test/tenant/B/service/api'))
    def test_no_client(self):
        with p.files(p.build()) as path:
            with self.assertRaises(ssl.SSLError):tb.connect(*tb.contexts(path,'mutual',client_cert=False))
    def test_server_eku_for_client(self):
        l=p.build()
        with p.files(l,client=l.server) as path:
            with self.assertRaises(ssl.SSLError):tb.connect(*tb.contexts(path,'mutual'))
    def test_sni(self):self.assertEqual(sa.run(),(p.HOST,'http/1.1','http/1.1'))
    def test_h2(self):self.assertEqual(sa.run(('http/1.1','h2'))[1:],('h2','h2'))
    def test_alpn_none(self):self.assertEqual(sa.run(('curso-test',))[1:],(None,None))
    def test_sni_reject(self):
        with self.assertRaises(ssl.SSLError):sa.run(hostname='other.test')

class ACME(unittest.TestCase):
    def test_states(self):
        o=ac.Order(['portal.test','api.test']);o.authorization('portal.test',True);self.assertEqual(o.status,ac.Status.PENDING)
        o.authorization('api.test',True);self.assertEqual(o.status,ac.Status.READY)
        o.finalize(['api.test','portal.test']);self.assertEqual(o.status,ac.Status.PROCESSING)
        o.complete(True);self.assertEqual(o.status,ac.Status.VALID)
    def test_invalid(self):
        o=ac.Order(['portal.test']);o.authorization('portal.test',False);self.assertEqual(o.status,ac.Status.INVALID)
    def test_before_ready(self):
        with self.assertRaises(ValueError):ac.Order(['portal.test']).finalize(['portal.test'])
    def test_wrong_csr(self):
        o=ac.Order(['portal.test']);o.authorization('portal.test',True)
        with self.assertRaises(ValueError):o.finalize(['api.test'])
    def test_non_lab(self):
        with self.assertRaises(ValueError):ac.Order(['example.com'])
    def test_dns_challenge(self):self.assertEqual(len(ac.dns_value(b'token-publico.thumbprint-publica')),43)

class Inventory(unittest.TestCase):
    def setUp(self):self.l=p.build()
    def test_key_pair(self):self.assertTrue(inv.same_key(self.l.server.cert,self.l.server.private))
    def test_other_key(self):self.assertFalse(inv.same_key(self.l.server.cert,self.l.client.private))
    def test_renew(self):self.assertEqual(inv.classify(self.l.server.cert,self.l.now),'renovar')
    def test_valid(self):self.assertEqual(inv.classify(self.l.root.cert,self.l.now),'vigente')
    def test_expired(self):self.assertEqual(inv.classify(self.l.server.cert,self.l.now+timedelta(days=8)),'vencido')
    def test_future(self):self.assertEqual(inv.classify(self.l.server.cert,self.l.now-timedelta(days=2)),'aun no valido')
    def test_inventory(self):self.assertEqual(len(inv.inventory(self.l.server.cert,self.l.now)['fingerprint_sha256']),64)

class Loopback(unittest.TestCase):
    def test_python(self):self.assertEqual(hl.run(),(True,'TLSv1.3'))
    @unittest.skipUnless(shutil.which('curl'),'curl no disponible')
    def test_curl(self):self.assertEqual(hl.run('curl'),(True,'TLSv1.3'))
    @unittest.skipUnless(shutil.which('openssl'),'OpenSSL no disponible')
    def test_openssl(self):self.assertEqual(hl.run('openssl'),(True,'TLSv1.3'))

@unittest.skipUnless(shutil.which('openssl'),'OpenSSL no disponible')
class CLI(unittest.TestCase):
    def test_verify(self):self.assertEqual(cli.run('verify'),(True,True))
    def test_chain(self):self.assertEqual(cli.run('missing-intermediate'),(True,False))
    def test_hostname(self):self.assertEqual(cli.run('wrong-name'),(True,False))
    def test_crl(self):self.assertEqual(cli.run('crl-revoked'),(True,False))
    def test_crl_clear(self):self.assertEqual(cli.run('crl-clear'),(True,True))
    def test_ip(self):self.assertEqual(cli.run('verify-ip'),(True,True))
    def test_eku(self):self.assertEqual(cli.run('purpose-client'),(True,False))
    def test_csr(self):self.assertEqual(cli.run('csr'),(True,True))

if __name__=='__main__':unittest.main()
