"""Vector público de prueba RFC 8032 §7.1, nunca usar esta semilla para datos reales."""
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
from firmas import verify
SEED=bytes.fromhex('9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60')
PUB=bytes.fromhex('d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a')
SIG=bytes.fromhex('e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155'+'5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b')
def demo():
    k=Ed25519PrivateKey.from_private_bytes(SEED);p=k.public_key();s=k.sign(b'')
    return p.public_bytes(Encoding.Raw,PublicFormat.Raw)==PUB,s==SIG,verify(p,'Ed25519',b'',s),verify(p,'Ed25519',b'x',s)
if __name__=='__main__':print('vector pública, firma, válida, modificado:',demo())
