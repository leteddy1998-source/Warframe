"""Prépare le dossier à publier. Ne transmet aucune clé privée."""
from editeur import make
from pathlib import Path
import hashlib,json,re
def publish(folder,new,bases,key):
    folder.mkdir(exist_ok=True,parents=True)
    version=re.match(rb'"""Warframe Market Assistant (\d+\.\d+\.\d+) ',new).group(1).decode()
    index={'version':version,'sha256':hashlib.sha256(new).hexdigest(),'sources':{}}
    for base in bases:
        data=make(base,new,key)
        if len(data)>65000000:raise ValueError('Correctif trop volumineux')
        sha=hashlib.sha256(data).hexdigest()
        (folder/(sha+'.wma')).write_bytes(data)
        index['sources'][hashlib.sha256(base).hexdigest()]=sha
    body=json.dumps(index,sort_keys=True).encode()
    if len(body)>65472:raise ValueError('Index trop grand')
    (folder/'canal.bin').write_bytes(key.sign(body)+body)
if __name__=='__main__':
    import sys,getpass
    from cryptography.hazmat.primitives.serialization import load_pem_private_key
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    if len(sys.argv)<4:raise SystemExit('python publier.py cle.pem nouvelle.pyw dossier_public [anciennes.pyw ...]')
    key=load_pem_private_key(Path(sys.argv[1]).read_bytes(),getpass.getpass('Mot de passe de la clé : ').encode())
    if not isinstance(key,Ed25519PrivateKey):raise ValueError('Clé Ed25519 requise')
    publish(Path(sys.argv[3]),Path(sys.argv[2]).read_bytes(),(Path(x).read_bytes() for x in sys.argv[4:]),key)
    print('Clé publique',key.public_key().public_bytes_raw().hex())
