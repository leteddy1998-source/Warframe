"""Création hors ligne d'un correctif signé, pour le responsable de publication."""
import hashlib,base64,json,re,difflib
from pathlib import Path
def make(old,new,signer):
    digest=lambda b:hashlib.sha256(b).hexdigest()
    version=re.match(rb'"""Warframe Market Assistant (\d+\.\d+\.\d+) ',new).group(1).decode()
    compile(new,'nouvelle.pyw','exec')
    a=old.splitlines(True);b=new.splitlines(True)
    offsets=[0]
    for line in a:offsets.append(offsets[-1]+len(line))
    blocks=[]
    for op,i,j,k,l in difflib.SequenceMatcher(None,a,b).get_opcodes():
        if op=='equal':blocks.append([offsets[i],offsets[j]])
        elif l>k:blocks.append(base64.b64encode(b''.join(b[k:l])).decode())
    data=json.dumps(dict(base=digest(old),sha=digest(new),version=version,blocks=blocks),separators=(',',':')).encode()
    return signer.sign(data)+data
if __name__=='__main__':
    import sys,getpass
    from cryptography.hazmat.primitives.serialization import load_pem_private_key
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    if len(sys.argv)!=5:raise SystemExit('python editeur.py ancienne.pyw nouvelle.pyw cle_privee_chiffree.pem sortie.wma')
    old,new,key,out=map(Path,sys.argv[1:])
    signer=load_pem_private_key(key.read_bytes(),getpass.getpass('Mot de passe de la clé : ').encode())
    if not isinstance(signer,Ed25519PrivateKey):raise ValueError('Clé Ed25519 requise')
    data=make(old.read_bytes(),new.read_bytes(),signer)
    with out.open('xb') as f:f.write(data)
    print('Clé publique',signer.public_key().public_bytes_raw().hex())
