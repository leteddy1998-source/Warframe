"""Reconstitue la V15.1 sans modifier un fichier existant."""
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
APP=ROOT/'Warframe_Market_Assistant_v15_1.pyw'
SHA='1de8f20e6dcc12d40c9523047133e078449f6c67e6042c8de44940bfd269c92e'
def assemble():
    content=b''.join((ROOT/'versions'/'15.1.0'/f'wma.part{i:02d}').read_bytes() for i in range(9))
    if hashlib.sha256(content).hexdigest()!=SHA:
        raise ValueError('Archive incomplète ou modifiée. Extraire de nouveau le ZIP.')
    if APP.exists():
        if APP.read_bytes()!=content:raise FileExistsError('Le fichier existant est différent. Utiliser un dossier vide pour préserver les mises à jour.')
    else:
        with APP.open('xb') as f:f.write(content)
    return APP
if __name__=='__main__':print(assemble())
