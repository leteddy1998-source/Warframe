#!/usr/bin/env python3
"""Tests complémentaires facultatifs : Tesseract (OCR réel) et Node.js (JS simulé).
Aucun jeu, compte, site ou service réel n'est ouvert. Pas d'installation automatique.
"""
from pathlib import Path
import ast, csv, io, os, shutil, subprocess, sys, tempfile
from unittest.mock import patch
import test_hors_ligne as qa

def main():
    app=qa.APP
    failures=0;ok=0;skips=0
    with tempfile.TemporaryDirectory(prefix='wma-extra-',dir=qa.HERE) as td:
        folder=Path(td)
        # Reconstitute only the app's local bridge JS; credentials are fixed fictional strings.
        source=app.read_text(encoding='utf-8-sig')
        bridge_line=next(line for line in source.splitlines() if line.strip().startswith('js=\'"use strict";') and 'const endpoint=' in line)
        js=ast.literal_eval(bridge_line.split('=',1)[1]).replace('__AUTH__','a'*64).replace('__PROOF__','b'*64)
        bridge=folder/'bridge.js';bridge.write_text(js,encoding='utf-8')
        node=shutil.which('node')
        if node:
            try:
                subprocess.run([node,'--check',str(bridge)],check=True,timeout=10)
                subprocess.run([node,str(qa.HERE/'test_bridge.js'),str(bridge)],check=True,timeout=15)
                ok+=1
            except (subprocess.SubprocessError,OSError) as exc:print('ÉCHEC JS :',type(exc).__name__);failures+=1
        else:print('IGNORÉ JS : Node.js absent.');skips+=1
        tesseract=shutil.which('tesseract')
        try:from PIL import Image,ImageDraw,ImageFont
        except ImportError:tesseract=None
        if tesseract:
            try:
                # Create a neutral artificial inventory. No screenshots of the user or a game.
                image=Image.new('RGB',(800,240),'white');draw=ImageDraw.Draw(image)
                candidates=[Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/'arial.ttf']
                font=None
                for p in candidates:
                    if p.is_file():font=ImageFont.truetype(str(p),36);break
                if font is None:font=ImageFont.load_default(size=36)
                draw.text((40,24),'Inventaire',fill='black',font=font)
                draw.text((40,95),'Objet Fictif x 4',fill='black',font=font)
                draw.text((40,165),'Autre Objet x 7',fill='black',font=font)
                img=folder/'inventaire_fictif.png';image.save(img)
                proc=subprocess.run([tesseract,str(img),'stdout','-l','eng','--psm','6','tsv'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=15,check=True)
                groups={}
                for row in csv.DictReader(io.StringIO(proc.stdout.decode('utf-8')),delimiter='\t'):
                    if row['level']!='5' or not row['text'].strip():continue
                    k=(row['block_num'],row['par_num'],row['line_num'])
                    g=groups.setdefault(k,{'words':[],'boxes':[]});g['words'].append(row['text']);g['boxes'].append([int(row[n]) for n in ('left','top','width','height')])
                rows=[dict(text=' '.join(g['words']),boxes=g['boxes'],x=g['boxes'][0][0],y=g['boxes'][0][1]) for g in groups.values()]
                # Only import app in a temporary environment with external access blocked.
                import socket
                with patch.dict(os.environ,{'HOME':td,'USERPROFILE':td,'APPDATA':td,'LOCALAPPDATA':td}),patch.object(socket.socket,'connect',qa.blocked),patch.object(socket.socket,'bind',qa.blocked),patch.object(socket,'create_connection',qa.blocked),patch.object(subprocess,'Popen',qa.blocked),patch('urllib.request.urlopen',qa.blocked):
                    m=qa.load_app()
                    result=m.origin_inventory(rows,{'objetfictif':'a','autreobjet':'b'})
                assert result=={'a':4,'b':7},'Pseudo-inventaire non reconnu : '+repr(rows)
                print('OCR Tesseract : 2 objets fictifs et leurs quantités correctement reconnus.');ok+=1
            except (AssertionError,OSError,ValueError,subprocess.SubprocessError) as exc:
                print('ÉCHEC OCR :',exc);failures+=1
        else:print('IGNORÉ OCR : Tesseract ou Pillow absent.');skips+=1
    print(f'BILAN COMPLÉMENTAIRE : {ok} modules réussis, {failures} échec(s), {skips} ignoré(s).')
    return int(bool(failures))

if __name__=='__main__':raise SystemExit(main())
