import os,subprocess,io,tempfile,sys
from pathlib import Path
from unittest.mock import patch
from PIL import Image,ImageDraw,ImageFont
import test_hors_ligne as qa
tmp=tempfile.TemporaryDirectory(dir=qa.HERE)
os.environ['LOCALAPPDATA']=tmp.name
M=qa.load_app()
def sample(scale=1):
    im=Image.new('RGB',(800,410),'#080a14');d=ImageDraw.Draw(im)
    font=ImageFont.truetype('arial.ttf' if os.name=='nt' else subprocess.check_output(['fc-match','-f','%{file}','DejaVu Sans']).decode(),26)
    d.text((25,6),'INVENTAIRE',font=font,fill='white')
    for x,label in [(180,'Culasse'),(520,'(Schéma)')]:
        d.rectangle([x-148,60,x+148,390],outline='#806d46')
        for i,s in enumerate(['Lex Prime -' if x==180 else 'Lex Prime',label]):d.text((x,300+i*34),s,anchor='mt',font=font,fill='#ddc584')
    d.text((417,96),'2',font=font,fill='#ddc584')
    if scale!=1:im=im.resize((int(im.width*scale),int(im.height*scale)))
    out=io.BytesIO();im.save(out,'PNG');return out.getvalue()
lookup={'lexprimeculasse':'receiver','lexprimeschema':'blueprint','lexprime':'lex'}

# Real ONNX inference with a controlled Windows result for the integration test.
deps=Path(os.environ['WMA_OCR_TEST']).resolve()
import base64,json
from types import SimpleNamespace as NS
flag=Path(tmp.name)/'enabled';flag.touch()
with patch.object(M,'dir15',return_value=deps),patch.object(M,'flag15',return_value=flag),patch.dict(os.environ,{'SystemRoot':'mock'}):
    try:
        for s in (1,.8,1.35):
            raw=sample(s);rows=M._reader15.read(raw)
            implicit=set();found,_=M.inventory165(rows,lookup,True,implicit)
            expected={'receiver':1,'blueprint':2}
            assert M.merge170([found],implicit)[0]==expected,(rows,found)
            def windows(*args,**kwargs):
                out=[dict(text='Lex Prime Culasse',boxes=[[100*s,300*s,145*s,26*s]],x=100*s,y=300*s),dict(text='Lex Prime Schéma',boxes=[[450*s,300*s,146*s,26*s]],x=450*s,y=300*s)]
                return NS(returncode=0,stdout=base64.b64encode(json.dumps(out).encode()))
            with patch.object(M.subprocess,'run',side_effect=windows):
                ans=M.batch16([raw],lookup,None,'test',lambda:False)
                print(s,ans[:2])
                assert ans[0]==expected and len(ans[3])==2
    finally:M._reader15.close()
