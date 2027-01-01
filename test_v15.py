import os,sys,unittest,tempfile,sqlite3,threading,io,subprocess
from pathlib import Path
from unittest.mock import Mock,patch
from types import SimpleNamespace as NS
import test_hors_ligne as qa
from editeur import make
tmp=tempfile.TemporaryDirectory(dir=qa.HERE)
os.environ['LOCALAPPDATA']=tmp.name
M=qa.load_app()
class V15(unittest.TestCase):
    def test_cache(self):
        api=Mock();api.item_offers.return_value=[{'price':11}]
        item={'slug':'a'}
        M.public15(api,item)[0]['price']=8
        self.assertEqual(M.public15(api,item)[0]['price'],11)
        api.item_offers.assert_called_once()
        M.public15(api,item,'ps4');M.public15(api,item,force=True);M.public15(api,item,session=True)
        self.assertEqual(api.item_offers.call_count,4)
    def test_expiry(self):
        api=Mock();api.item_offers.return_value=[]
        with patch.object(M.time,'monotonic',side_effect=[1,62,63]):
            for _ in range(2):M.public15(api,{'slug':'b'})
        self.assertEqual(api.item_offers.call_count,2)
    def test_partial(self):
        with patch.object(M.time,'sleep'):
            emit=Mock()
            r=M.prices15('abc',Mock(side_effect=[8,Exception('introuvable'),5]),emit,lambda:False)
            self.assertEqual(r,{'a':8,'c':5});self.assertEqual(emit.call_count,2)
    def test_limit(self):
        read=Mock(side_effect=Exception('HTTP 429'))
        self.assertEqual(M.prices15('abc',read,Mock(),lambda:False),{})
        read.assert_called_once()
    def test_cancel(self):
        read=Mock();M.prices15('ab',read,Mock(),lambda:True);read.assert_not_called()
    def test_low_score(self):
        self.assertEqual(M.boxes15([([], 'Test',.4)]),[])
    def test_health(self):
        p=M.history_path()
        with sqlite3.connect(p) as db:db.execute('CREATE TABLE IF NOT EXISTS t (n)')
        db.close()
        a=NS(vision=NS(path=p),origin=NS(path=p),qengine=None)
        self.assertIn('transactions.db · ok',M.diagnostic15(a))
    def test_corruption(self):
        path=Path(tmp.name)/'model';path.write_bytes(b'bad')
        q=NS(cuda=False,semantic=False,asset=lambda n:path,shutdown=threading.Event())
        a=NS(vision=NS(path=path),origin=NS(path=path),qengine=q)
        with patch.object(M,'QBASE',('model',)),patch.dict(M.QFILES,{'model':(3,M.digest15(b'abc'))}):
            self.assertIn('À réparer',M.diagnostic15(a,True))
    def test_gpu_fallback(self):
        reader=M.Reader15()
        with patch.object(M,'dmlflag15') as flag,patch.object(reader,'infer',side_effect=[[],['cpu'],['cpu']]) as run:
            flag.return_value.exists.return_value=True
            self.assertEqual(reader.read(b'test'),['cpu'])
            self.assertEqual(reader.read(b'test'),['cpu'])
            self.assertEqual([x.args[1] for x in run.call_args_list],[True,False,False])
    def test_progress(self):
        v=M.Vision12.__new__(M.Vision12);v.version=3;v.request=0;v.prices={};v.platform='pc'
        v.a=NS(api=Mock(),byslug={'a':{'slug':'a'},'b':{'slug':'b'}})
        v.a.api.item_offers.return_value=[]
        v.events=M.queue.Queue();v.note=Mock();v.refresh=Mock();v.save=Mock()
        def fake(fn,done):
            res=fn(lambda:False)
            tag,i,cb,pair,err=v.events.get_nowait();self.assertEqual((tag,i),(3,1))
            cb(pair);self.assertEqual(list(v.prices),['a'])
            done(res);self.assertEqual(list(v.prices),['a','b'])
        v.task=fake
        with patch.object(M,'v12_quote',return_value=(10,8,2,1,1)),patch.object(M.time,'sleep'):
            v.prices_for(['a','b'])
    def test_channel(self):
        from publier import publish
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        key=Ed25519PrivateKey.generate()
        cfg=dict(url='https://example.org/canal',key=key.public_key().public_bytes_raw().hex())
        folder=Path(tmp.name)/'public'
        old=b'"""Warframe Market Assistant 15.2.0 test"""\nx=1\n'
        new=old.replace(b'15.2.0',b'15.2.1')
        def read(url,limit):return (folder/url.split('/')[-1]).read_bytes()
        publish(folder,old,[],key)
        self.assertIsNone(M.find151(cfg,old,read))
        publish(folder,new,[old],key)
        info=M.find151(cfg,old,read)
        with self.assertRaises(ValueError):M.find151(cfg,b'bad',read)
        with self.assertRaises(ValueError):M.find151(cfg,old,lambda *a:b'bad')
        with self.assertRaises(ValueError):M.base151('http://example.org')
        target=Path(tmp.name)/'canal.pyw';target.write_bytes(old)
        with self.assertRaises(ValueError):M.apply151(info,cfg,old,target,lambda *a:b'bad')
        self.assertEqual(target.read_bytes(),old)
        M.apply151(info,cfg,old,target,read)
        self.assertEqual(target.read_bytes(),new)
        M.restore15(target);self.assertEqual(target.read_bytes(),old)
    def test_offline_start(self):
        a=NS(root=Mock())
        with patch.object(M,'channel151',return_value=Path(tmp.name)/'offline.json') as channel,patch.object(M,'find151',side_effect=TimeoutError('offline')),patch.object(M.messagebox,'showinfo') as popup:
            channel().write_text('{}')
            a.root.grab_current.return_value=None
            M.poll151(a)
            import time
            for i in range(100):
                if not a.checking151:break
                time.sleep(.02);a.root.after.call_args.args[1]()
            self.assertEqual(a.update_status151,'offline')
            popup.assert_not_called()
    def test_auto152(self):
        from publier import publish
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        key=Ed25519PrivateKey.generate()
        cfg=dict(url='https://example.org/canal',key=key.public_key().public_bytes_raw().hex())
        folder=Path(tmp.name)/'auto'
        old=b'"""Warframe Market Assistant 15.2.0 test"""\nx=1\n'
        new=old.replace(b'15.2.0',b'15.2.1')
        target=Path(tmp.name)/'auto.pyw';target.write_bytes(old)
        def read(url,limit):return (folder/url.split('/')[-1]).read_bytes()
        publish(folder,old,[],key)
        self.assertIn('Aucune',M.check152(target,read,cfg=cfg))
        publish(folder,new,[old],key)
        with self.assertRaises(ValueError):M.check152(target,read,cfg=dict(cfg,key='00'*32))
        self.assertEqual(target.read_bytes(),old)
        self.assertEqual(M.check152(target,read,cfg=cfg),'installed')
        self.assertEqual(target.read_bytes(),new)
        M.restore15(target);self.assertEqual(target.read_bytes(),old)
    def test_official152(self):
        data=(qa.HERE/'canal/canal.bin').read_bytes()
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(M.OFFICIAL152['key'])).verify(data[:64],data[64:])
        self.assertIn('Aucune',M.check152(qa.APP,lambda *a:data))
    def test_pause152(self):
        M.switch152()
        with patch.object(M.tk,'Tk') as ui:
            M.boot152(qa.APP);ui.assert_not_called()
        M.switch152()
    def test_receive_progress(self):
        import io
        source=io.BytesIO(b'x'*123456);source.headers={'Content-Length':'123456'}
        reports=[]
        self.assertEqual(len(M.receive152(source,200000,reports.append)),123456)
        self.assertEqual(reports,[('bytes',65536,123456),('bytes',123456,123456)])
        source.seek(0);source.headers['Content-Length']='123457'
        with self.assertRaises(ValueError):M.receive152(source,200000,reports.append)
    def test_splash(self):
        with patch.object(M,'tk') as tk,patch.object(M,'ttk') as ttk,patch.object(M,'center152'):
            draw=M.splash152(Mock())
            draw((1,'Téléchargement','Données'));draw(('bytes',50,100))
            ttk.Progressbar.return_value.configure.assert_called_with(mode='determinate',maximum=100,value=50)
            draw(('bytes',120,0));draw((4,'Terminé','Ouverture'))
            ttk.Progressbar.return_value.configure.assert_called_with(mode='determinate',maximum=1,value=1)
    def test_notes(self):
        with patch.object(M,'tk') as tk,patch.object(M,'ttk'),patch.object(M,'center152'):
            M.changes152(NS())
            self.assertEqual(tk.Text.return_value.insert.call_count,len(M.NOTES152)*2)
    def test_signed_upgrade_full(self):
        old=qa.HERE/'versions'/'15.1.0'
        if not old.exists():self.skipTest('Assemblage GitHub absent')
        source=b''.join((old/f'wma.part{i:02d}').read_bytes() for i in range(9))
        target=Path(tmp.name)/'wma-upgrade.pyw';target.write_bytes(source)
        def read(url,limit):return (qa.HERE/'canal'/url.split('/')[-1]).read_bytes()
        with patch.object(M,'VERSION151',(15,1,0)):
            self.assertEqual(M.check152(target,read),'installed')
        self.assertEqual(target.read_bytes(),qa.APP.read_bytes())
        self.assertEqual(target.with_suffix('.pyw.bak').read_bytes(),source)
    def test_signed(self):
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        key=Ed25519PrivateKey.generate();pub=key.public_key().public_bytes_raw().hex()
        old=b'"""Warframe Market Assistant 15.2.0 test"""\nx=1\n'
        new=old.replace(b'15.2.0',b'15.2.1')
        packet=make(old,new,key)
        self.assertEqual(M.verify15(packet,pub,old),(new,'15.2.1'))
        with self.assertRaises(ValueError):M.verify15(packet+b'!',pub,old)
        with self.assertRaises(ValueError):M.verify15(packet,pub,new)
        with self.assertRaises(ValueError):M.verify15(packet,'00'*32,old)
        p=Path(tmp.name)/'app.pyw';p.write_bytes(old)
        M.replace15(p,old,new);self.assertEqual(p.read_bytes(),new)
        M.restore15(p);self.assertEqual(p.read_bytes(),old)
        p.with_suffix('.pyw.bak').write_bytes(b'bad')
        with self.assertRaises(ValueError):M.restore15(p)
    def test_real_ocr(self):
        from PIL import Image,ImageDraw,ImageFont
        deps=Path(os.environ.get('WMA_OCR_TEST',str(M.dir15()))).resolve()
        if not (deps/'rapidocr_onnxruntime').is_dir():self.skipTest('Définir WMA_OCR_TEST avec le dossier du moteur')
        font='arial.ttf' if os.name=='nt' else subprocess.check_output(['fc-match','-f','%{file}','DejaVu Sans']).decode()
        with patch.object(M,'dir15',return_value=deps):
            try:
                for title,scene in [('REWARDS','Fissure'),('INVENTAIRE','Inventaire')]:
                    im=Image.new('RGB',(960,460),'#102332');d=ImageDraw.Draw(im)
                    for i,t in enumerate([title,'Nova Prime','Paris Prime']):
                        d.text((80,45+i*110),t,font=ImageFont.truetype(font,38),fill='white')
                    b=io.BytesIO();im.save(b,'BMP')
                    rows=M._reader15.read(b.getvalue());lines=[r['text'] for r in rows]
                    self.assertEqual(M.origin_scene(lines),scene)
                    self.assertEqual(M.v12_parse(lines,{'novaprime':'nova','parisprime':'paris'}),['nova','paris'])
            finally:M._reader15.close()
if __name__=='__main__':unittest.main(verbosity=2)
