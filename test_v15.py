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
    def test_account165(self):
        order=dict(type='sell',itemId='1',id='sale',quantity=2,platinum=8,userId='abc',visible=False)
        api=Mock(sync_ok=False,user_id='abc',private165=[order,order])
        api.sync_orders.return_value=[]
        self.assertEqual(M.stock_orders165(api),[order])
        api.private165=None
        with self.assertRaises(M.MarketError):M.stock_orders165(api)
        api.sync_ok=True;api.sync_orders.return_value=[dict(order,userId='wrong')]
        with self.assertRaises(M.MarketError):M.stock_orders165(api)
    def test_stock_link165(self):
        a=Mock(running=False,byid={'item':{'slug':'forma'}})
        order=dict(id='sale',itemId='item',type='sell',quantity=2,visible=False,platinum=6)
        a.api.sync_orders.return_value=[order,order]
        a.api.sync_ok=True
        a.job=lambda title,work,done:done(work())
        v=a.vision;v.key.return_value='pc';v.busy=False
        v.recalc=lambda:setattr(v,'held',M.v12_available({},a.byid,v.orders or [],False,set(),{})[0])
        page=Mock(a=a,v=v,owner='pc')
        M.Stock12.sync(page,True)
        self.assertEqual(a.mine,[order])
        self.assertEqual(v.held,{'forma':2})
        self.assertEqual(M.state165(True,5,v.held['forma'],True,False,False),('En vente',3))
    def test_orders165(self):
        items={'1':dict(slug='a'),'2':dict(slug='kit_set')}
        order=dict(type='sell',itemId='1',id='sale',quantity=2,visible=False)
        orders=[order,dict(order),dict(order,id='buy',type='buy'),dict(order,id='past',closed=True)]
        held,free,w=M.v12_available({'a':5},items,orders,False,set(),{})
        self.assertEqual((held,free,w),({'a':2},{'a':3},[]))
        self.assertEqual(len(M.market_index12(orders)['1','sell']),1)
        self.assertEqual(M.state165(True,5,2,True,True,False),('En vente',2))
        self.assertEqual(M.state165(True,5,0,False,False,False),('Pas en vente',5))
        self.assertEqual(M.state165(False,5,0,False,False,False),('À vérifier',None))
        orders.append(dict(order,id='set',itemId='2',quantity=1))
        self.assertEqual(M.v12_available({'a':5},items,orders,True,set(),{'kit_set':{'a':2}})[1],{'a':0})
        with self.assertRaises(ValueError):M.v12_available({'a':5},items,[order,dict(order,quantity=3)],False,set(),{})
    def test_rewards165(self):
        def row(t,x,y):return dict(text=t,x=x,y=y,boxes=[[x,y,120,18]])
        rows=[row('Atlas Prime',15,40),row('Paris Prime',320,40),row('Châssis',15,65),row('Grip',320,65)]
        self.assertEqual(M.rewards165(rows,{'atlasprimechassis':'a','parisprimegrip':'b'}),['a','b'])
        v=Mock(keys=['a','b']);v.quote.side_effect={'a':(12,6),'b':(10,9)}.get
        v.criterion.get.return_value='Vendre'
        self.assertEqual(M.Vision12.best(v),{'a'})
        v.criterion.get.return_value='Vendre vite'
        self.assertEqual(M.Vision12.best(v),{'b'})
    def test_embedded165(self):
        self.assertFalse(hasattr(M,'v12_frame') or hasattr(M,'chat_ocr') or hasattr(M.Vision12,'start122'))
        v=Mock(w=None);v.a.page='Stock'
        with patch.object(M.tk,'Toplevel') as top:
            M.Vision12.open(v,3)
            v.a.show.assert_called_once_with('Outils')
            self.assertEqual(v.a.tool_tab165,3)
            top.assert_not_called()
    def test_paste165(self):
        import json,base64
        png=b'\x89PNG\r\n\x1a\nillustration'
        reply=NS(returncode=0,stdout=base64.b64encode(json.dumps([dict(text='Forma x 7')]).encode()))
        with patch.object(M,'flag15',return_value=Path('missing165')),patch.dict(os.environ,{'SystemRoot':'mock'}),patch.object(M.subprocess,'run',side_effect=[NS(returncode=0,stdout=png),reply,NS(returncode=11,stdout=b'')]) as proc:
            self.assertEqual(M.image165(None,{'forma':'f'})[0],{'f':7})
            self.assertEqual(proc.call_args.kwargs['input'],png)
            self.assertFalse(M.image165(None,{'forma':'f'})[0])
    def test_grid165(self):
        rows=[dict(text='12 24',boxes=[[45,50,20,20],[340,50,20,20]]),dict(text='Atlas Prime Forma',boxes=[[40,160,50,20],[100,160,55,20],[340,160,50,20]])]
        lookup={'atlasprime':'a','forma':'f'}
        self.assertEqual(M.inventory165(rows,lookup)[0],{'a':12,'f':24})
        self.assertEqual(M.inventory165(rows[1:],lookup)[0],{})
        self.assertEqual(M.inventory165(rows[1:],lookup,True)[0],{'a':0,'f':0})
        self.assertEqual(M.inventory165([dict(text='Inventaire'),dict(text='Forma 12')],lookup)[0],{'f':12})
    def test_persistence165(self):
        with tempfile.TemporaryDirectory() as td:
            f=object.__new__(M.Fusion122)
            f.v=Mock(w=None,counts={},alias={'forma':'forma','atlasprime':'a'},path=Path(td)/'test.sqlite')
            f.v.key.return_value='pc';f.a=Mock(stock_page=None);f.generation=0
            f.reload()
            rows=[dict(text=t) for t in ('Inventaire','Forma x 4','Atlas Prime')]
            f.observe([r['text'] for r in rows],rows)
            f.reload()
            self.assertEqual({k:v[0] for k,v in f.seen.items()},{'forma':4,'a':0})
            f.ingest165({'forma':0},True)
            self.assertEqual(f.seen['forma'][0],4)
            f.v.key.return_value='other';f.reload()
            self.assertFalse(f.seen)
    def test_image165(self):
        import json,base64
        reply=NS(returncode=0,stdout=base64.b64encode(json.dumps([dict(text='Forma x 7')]).encode()))
        with patch.object(M,'flag15',return_value=Path('missing165')),patch.dict(os.environ,{'SystemRoot':'mock'}),patch.object(M.subprocess,'run',return_value=reply) as proc:
            self.assertEqual(M.image165(__file__,{'forma':'f'})[0],{'f':7})
            self.assertEqual(proc.call_args.kwargs['env']['LUMEN_CAPTURE'],__file__)
    def test_partial164(self):
        import struct,base64,json
        raw=struct.pack('<I',85)+b''.join(struct.pack('<BB3sI',0,0,('A'+str(i)).encode(),2) for i in range(1,85))
        r=M.fusion_relics(json.dumps(base64.b64encode(raw).decode()).encode())
        self.assertIsInstance(r,M.Partial164);self.assertEqual(len(r),84)
        f=Mock(relics={('Axi A1','Intacte'):3},secret=b'previous')
        M.Fusion122.apply162(f,(r,None,None,''))
        f.save.assert_not_called();self.assertEqual(f.relics,{('Axi A1','Intacte'):3})
        for b in (raw[:-1],raw[:-9],raw[:4]):
            with self.assertRaises(ValueError):M.fusion_relics(b)
    def test_stock164(self):
        def row(t,x,y,w):return dict(text=t,x=x,y=y,boxes=[[x,y,w,20]])
        rows=[row('Inventaire / Tous',10,10,200),row('12',40,80,25),row('Atlas Prime',45,185,120),row('Châssis',65,209,80),row('4x',305,80,20),row('Forma',320,186,95)]
        f=Mock(profile='pc',previous={},seen={},accepted={})
        f.v.key.return_value='pc';f.v.alias={'atlasprimechassis':'atlas','forma':'forma'};f.v.counts={}
        f.ingest165=lambda found,manual:M.Fusion122.ingest165(f,found,manual)
        for i in range(3):M.Fusion122.observe(f,[r['text'] for r in rows],rows)
        self.assertEqual({k:v[0] for k,v in f.seen.items()},{'atlas':12,'forma':4})
        f.save.assert_called_once()
        self.assertEqual(M.origin_inventory(rows[1:],f.v.alias),{})
        self.assertNotIn('atlas',M.origin_inventory(rows+[row('9',65,90,25)],f.v.alias))
    def test_silent163(self):
        import gzip,base64,struct
        raw=struct.pack('<IBB3sI',1,1,3,b'A12',5)
        with patch.object(M.webbrowser,'open') as browser,patch.object(M.http.client,'HTTPSConnection') as conn,patch.object(M.subprocess,'Popen') as popen:
            response=conn.return_value.getresponse.return_value
            response.status=200
            for body in (raw,gzip.compress(raw),base64.b64encode(raw),gzip.compress(b'"'+base64.b64encode(raw)+b'"')):
                response.read.return_value=body
                self.assertEqual(M.fusion_remote('demo123'),{('Meso A12','Radieuse'):5})
            browser.assert_not_called();popen.assert_not_called()
        self.assertFalse(hasattr(M,'LumenGEP'))
        for data in (raw[:-1],gzip.compress(raw)[:-4],gzip.compress(b'a'*1500001)):
            with self.assertRaises(ValueError):M.fusion_relics(data)
    def test_interval163(self):
        f=Mock(secret=b'fake',pending=False,sync_paused=False,enabled=False,profile='x',next=600)
        f.v.key.return_value='x'
        f.results.get_nowait.side_effect=M.queue.Empty
        with patch.object(M.time,'monotonic',side_effect=[599,600]):
            M.Fusion122.tick(f);f.fetch.assert_not_called()
            M.Fusion122.tick(f);f.fetch.assert_called_once()
            f.sync_paused=True;M.Fusion122.tick(f);f.fetch.assert_called_once()
    def test_public162(self):
        for raw in ('Demo+123==','"Demo+123=="','Public Token: Demo%2B123%3D%3D','https://stats.alecaframe.com/?token=Demo+123==','https://alecaframe.com/#/stats?publicToken=Demo%2B123%3D%3D','https://www.alecaframe.com/share/Demo%2B123=='):
            self.assertEqual(M.public162(raw),'Demo+123==')
        for raw in ('https://evil.invalid/?token=test123','https://alecaframe.com.evil.invalid/?token=abcde','https://stats.alecaframe.com/?userHash=aaaaa','http://alecaframe.com/?token=aaaaa','https://alecaframe.com/?token=test1&token=test2','userHash: abcde','bad token'):
            with self.assertRaises(ValueError):M.public162(raw)
    def test_keep162(self):
        f=NS(secret=b'old',relics={'old':2},sync_paused=True,stats=False,stats_note='',last=4,v=NS(w=None,note=Mock()),save=Mock(return_value=False),draw=Mock())
        M.Fusion122.apply162(f,(None,None,b'new','Refus'))
        f.save.assert_not_called();self.assertEqual(f.secret,b'old')
        M.Fusion122.apply162(f,({},None,b'new',''))
        self.assertEqual(f.secret,b'old');self.assertEqual(f.relics,{'old':2})
        f.save.return_value=True
        M.Fusion122.apply162(f,({},None,b'new',''))
        self.assertEqual(f.secret,b'new');self.assertFalse(f.sync_paused)
    def test_api162(self):
        with patch.object(M.http.client,'HTTPSConnection') as conn:
            reply=conn.return_value.getresponse.return_value
            reply.status=403
            with self.assertRaises(PermissionError):M.fusion_remote('demo123')
            reply.status=429
            with self.assertRaises(RuntimeError) as err:M.fusion_remote('demo123')
            self.assertIn('Limite',M.issue162(err.exception))
            reply.status=200;reply.read.return_value=b'"AAAAAA=="'
            self.assertEqual(M.fusion_remote('demo+123'),{})
            self.assertIn('publicToken=demo%2B123',conn.return_value.request.call_args.args[1])
            self.assertNotIn('secret',M.issue162(ValueError('secret')))
    def test_module_panel161(self):
        a=Mock(qengine=None,recall_book=None)
        a.vision.scan=None;a.fusion.secret=None;a.fusion.chat=False
        a.wf_journal.enabled=True;a.wf_journal.gep=None;a.wf_journal.gep_auto=False
        a.game_translation_loader.pause_online=False
        buttons=[];labels=[]
        def button(*args,**kw):
            b=Mock();buttons.append(b);return b
        def label(*args,**kw):
            labels.append(kw.get('text',''));return Mock()
        def var(**kw):
            v=Mock();v.get.return_value=kw['value'];return v
        tabs=Mock();tabs.index.return_value=0
        with patch.object(M,'tk') as tk,patch.object(M,'ttk'),patch.object(M,'installed15',return_value=False),patch.object(M,'web154',return_value=False),patch.object(M,'ow_installed',return_value=False):
            tk.Button.side_effect=button;tk.Label.side_effect=label;tk.StringVar.side_effect=var
            M.modules161(a,Mock(),Mock(),tabs,lambda:True)
            names=[x for x in labels if '   /   ' in x]
            self.assertEqual(len(names),len(set(names)))
            def click(name):buttons[1+names.index(name)].configure.call_args.kwargs['command']()
            self.assertFalse(any('MP visibles' in n or 'Fissures et inventaire' in n for n in names))
            click('Captures   /   OCR ONNX');tabs.select.assert_called_once_with(2)
    def test_lumen_suspend161(self):
        q=Mock(mode='Éco',busy=False,busy_answer=False,semantic=True)
        M.flip_lumen161(q,'mode');self.assertEqual(q.mode,'Atlas seul')
        q.stop.assert_called_once()
        M.flip_lumen161(q,'mode');self.assertEqual(q.mode,'Éco')
        M.flip_lumen161(q,'semantic');q.embed.halt.assert_called_once()
        q.busy_answer=True
        with self.assertRaises(ValueError):M.flip_lumen161(q,'deep')
    def test_translation161(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as td:
            loader=NS(path=Path(td)/'tr.db',cv=threading.Condition(),pause_local=False,pause_online=False)
            M.translation161(loader,True)
            self.assertTrue(loader.pause_local);self.assertFalse(loader.pause_online)
            M.translation161(loader,False)
            self.assertTrue((Path(td)/'pause_online.flag').exists())
            M.translation161(loader,True)
            self.assertFalse((Path(td)/'pause_local.flag').exists())
            self.assertTrue(loader.pause_online)
    def test_reopen161(self):
        a=Mock();M.startup_center(a,modules=True)
        a.startup_window.tabs161.select.assert_called_once_with(0)
    def test_sync161(self):
        a=Mock()
        with tempfile.TemporaryDirectory(dir=tmp.name) as td:
            a.vision.path=Path(td)/'sync.db';a.vision.key.return_value='local'
            f=M.Fusion122(a);f.secret=b'test';f.sync_paused=True
            self.assertTrue(f.save());f.reload()
            self.assertTrue(f.sync_paused);self.assertEqual(f.secret,b'test')
    def test_py315_target(self):
        with patch.object(M,'os',NS(name='nt')),patch.object(M.sys,'version_info',(3,15,3)),patch.object(M.platform,'machine',return_value='AMD64'):
            self.assertTrue(M.private160())
            self.assertEqual(M.target160('cryptography'),[])
            for package in ('onnxruntime-directml','rapidocr-onnxruntime==1.4.4'):
                target=M.target160(package)
                self.assertIn('cp314',target);self.assertIn('win_amd64',target)
    def test_py314_unchanged(self):
        with patch.object(M.sys,'version_info',(3,14,11)):
            self.assertFalse(M.private160())
            self.assertEqual(M.executable160(),M.python15())
    def test_corrupt_python(self):
        with self.assertRaises(ValueError):M.unpack160(b'incomplete',Path(tmp.name)/'bad')
    def test_private_vision_install(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as td,patch.object(M,'dir15',return_value=Path(td)),patch.object(M,'private160',return_value=True),patch.object(M.sys,'version_info',(3,15,3)),patch.object(M,'prepare160') as prep,patch.object(M.subprocess,'run',return_value=NS(returncode=0)) as run:
            M.install15('rapidocr-onnxruntime==1.4.4')
            prep.assert_called_once()
            cmd=run.call_args.args[0]
            self.assertIn('cp314',cmd);self.assertIn('onnxruntime',cmd)
            self.assertNotEqual(M.executable160(),M.python15())
            self.assertFalse(M.installed15())
            self.assertEqual(M.dml15().parent,M.vision159())
    def test_versions159(self):
        for v in (12,13,14):
            with patch.object(M.sys,'version_info',(3,v)):
                req=M.packages159('rapidocr-onnxruntime==1.4.4')
                self.assertEqual(req,['rapidocr==3.10.1','onnxruntime'] if v>=13 else ['rapidocr-onnxruntime==1.4.4'])
                self.assertIn('sympy',M.packages159('onnxruntime-directml'))
    def test_errors159(self):
        for raw,expected in [(b'No matching distribution found for numpy','numpy'),(b'no module named pip','pip absent'),(b'WinError 112','Espace'),(b'CERTIFICATE_VERIFY_FAILED','Certificat'),(b'WinError 5','refus')]:
            t=M.error159(NS(stderr=raw,stdout=b'private path',returncode=1),'onnxruntime-directml')
            self.assertIn(expected,t);self.assertNotIn('private path',t)
    def test_modern159(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.object(M,'dir15',return_value=Path(d)),patch.object(M,'modern159',return_value=True):
            for name in ('rapidocr','onnxruntime','numpy','cv2'):
                f=M.vision159()/name;f.mkdir(parents=True);(f/'__init__.py').touch()
            self.assertTrue(M.installed15())
            self.assertEqual(M.dml15().parent,M.vision159())
    def test_worker159(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d:
            root=Path(d)
            (root/'onnxruntime.py').write_text('def disable_telemetry_events(): pass')
            (root/'cv2.py').write_text('def setNumThreads(n): pass')
            (root/'rapidocr').mkdir()
            (root/'rapidocr/__init__.py').write_text("""from types import SimpleNamespace as N
class RapidOCR:
    def __init__(self,params):
        self.text_rec=None
        assert params['EngineConfig.onnxruntime.use_dml']==False
    def __call__(self,b):
        return N(boxes=[N(tolist=lambda:[[0,0],[10,10]])],txts=['Nova'],scores=[.95])
""")
            result=subprocess.run([sys.executable,'-I','-c',M._OCR15,d,'cpu'],input=b'eA==\n',capture_output=True,check=True)
            self.assertIn(b'Nova',result.stdout)
    def test_overwolf_transfer(self):
        def receive(b,size=None,limit=4096):
            r=io.BytesIO(b);r.geturl=lambda:'https://download.overwolf.com/'
            r.headers={'Content-Length':str(len(b) if size is None else size)}
            f=io.BytesIO()
            M.ow_receive158(r,f,Mock(),limit)
            return f.getvalue()
        data=b'MZ'+b'A'*1000
        packed=M.gzip.compress(data)
        self.assertEqual(receive(data),data)
        self.assertEqual(receive(packed),data)
        with self.assertRaises(ValueError):receive(packed,len(data))
        with self.assertRaises(ValueError):receive(packed,limit=100)
        with self.assertRaises(ValueError):receive(M.gzip.compress(b'<html>'))
        with self.assertRaises(EOFError):receive(packed[:-4])
    def test_overwolf_signature_required(self):
        for aleca in (True,False):
            r=io.BytesIO(M.gzip.compress(b'MZtest'))
            r.geturl=lambda:'https://download.overwolf.com/'
            r.headers={}
            with patch.object(M.ur,'urlopen',return_value=r),patch.dict(M.os.environ,{'SystemRoot':'mock'}),patch.object(M.subprocess,'run',return_value=NS(returncode=42)) as ps:
                self.assertIn('Signature Overwolf non validée',M.ow_install(Mock(),aleca))
                ps.assert_called_once()
    def test_batch_plan(self):
        self.assertEqual(M.plan157({'gpu','aleca','ow','ocr'}),['aleca','ocr','gpu'])
        self.assertEqual(M.plan157({'ow'}),[])
    def test_batch_click(self):
        a=Mock(startup_window=None,login_in_progress=False,auto_login_pending=False,installing_french=False,pending15=False,qengine=None)
        a.vision.key.return_value=a.fusion.profile='test'
        a.fusion.downloading=False;a.wf_journal.ow_job=None
        preview=Mock(return_value=True);preview.chosen.return_value={'aleca'}
        with patch.object(M,'tk') as tk,patch.object(M,'ttk'),patch.object(M,'space153',return_value=(Mock(),Mock(),preview)),patch.object(M,'models153',return_value={'ow':(1,2),'aleca':(1,2)}),patch.object(M,'messagebox') as box,patch.object(M.shutil,'disk_usage',return_value=NS(free=200)):
            w=tk.Toplevel.return_value
            w.winfo_screenwidth.return_value=w.winfo_screenheight.return_value=900
            w.winfo_reqwidth.return_value=w.winfo_reqheight.return_value=600
            M.startup_center(a)
            preview.notify({'aleca'})
            a.button.return_value.configure.assert_called_with(text='Installer et continuer')
            a.button.call_args_list[0].args[2]()
            a.fusion.install.assert_called_once_with(w)
            w.destroy.assert_not_called()
            w.after.call_args.args[1]()
            preview.refresh.assert_called_once()
            w.destroy.assert_not_called()
    def test_lumen_unique157(self):
        rows=[('history','A','','old'),('atlas','Nova','',''),('question','NOVA','',''),('atlas','Paris','',''),('atlas','Frost','',''),('atlas','Volt','','')]
        self.assertEqual([r[1] for r in M.unique157(rows)],['Nova','Paris','Frost'])
    def test_lumen_replace157(self):
        h=Mock(search_timer='old')
        M.AtlasHub.submit157(h)
        h.recall.hide.assert_called_once()
        h.root.after_cancel.assert_called_once_with('old')
        h.entry.selection_range.assert_called_once_with(0,'end')
        self.assertIsNone(h.search_timer)
    def test_lumen_empty157(self):
        h=Mock(closed=False);h.query.get.return_value=''
        r=NS(h=h,hide=Mock())
        M.SearchRecall.schedule(r)
        r.hide.assert_called_once();h.root.after.assert_not_called()
    def test_aleca_confirm(self):
        host=Mock()
        f=NS(downloading=False)
        with patch.object(M,'ow_installed',return_value=False),patch.object(M,'os',NS(name='nt')),patch.object(M,'messagebox') as box,patch.object(M,'ow_install') as dl:
            box.askyesno.return_value=False
            M.Fusion122.install(f,host)
            self.assertIs(box.askyesno.call_args.kwargs['parent'],host)
            dl.assert_not_called()
    def test_aleca_follow(self):
        host=Mock();f=NS(downloading=False,a=Mock())
        with patch.object(M,'ow_installed',return_value=False),patch.object(M,'os',NS(name='nt')),patch.object(M,'messagebox') as box,patch.object(M.webbrowser,'open'),patch.object(M,'ow_install',return_value='Refus Windows'),patch.object(M.threading,'Thread',side_effect=lambda target,**kw:NS(start=target)):
            M.Fusion122.install(f,host)
            self.assertFalse(f.downloading)
            self.assertEqual(f.install_status,'Refus Windows')
            self.assertEqual(box.askyesno.call_count,2)
    def test_aleca_wait(self):
        with patch.object(M,'ow_installed',return_value=True),patch.object(M,'aleca154',side_effect=[False]*7+[True]),patch.object(M.time,'sleep') as sleep:
            self.assertIn('détectés',M.wait_aleca(Mock()))
            self.assertEqual(sleep.call_count,7)
    def test_aleca_timeout(self):
        with patch.object(M,'ow_installed',return_value=False),patch.object(M.time,'sleep'):
            self.assertIn('non détectée',M.wait_aleca(Mock()))
    def test_cpu156(self):
        with patch.object(M.os,'cpu_count',return_value=4):
            c=M.Cpu156();c.job=None;c.previous=0;c.started=0
            c.read=Mock(side_effect=[1,1.7,2,4,4.1,None,5])
            for i,expected in enumerate([True,True,False,True,False,False,False],1):
                c.update(i*5,i>=4)
                self.assertEqual(c.pressure,expected)
            self.assertIsNone(c.recent)
    def test_cpu_report156(self):
        c=M.Cpu156();c.job=None
        now=M.time.monotonic()
        c.history.extend([(True,7,5,now)]*6+[(False,2,5,now)]*6+[(False,99,5,now-310)])
        s=c.report()
        self.assertIn('2.0 %',s[1]);self.assertIn('7.0 %',s[2])
        self.assertIn('principal seul',s[0])
    def test_cpu_job156(self):
        import ctypes
        c=M.Cpu156();c.job=True;c.k=Mock()
        def query(job,mode,p,size,unused):
            self.assertEqual(size,48)
            p._obj[0]=12000000;p._obj[1]=8000000
            return 1
        c.k.QueryInformationJobObject.side_effect=query
        self.assertEqual(c.read(),2)
    def test_cadence156(self):
        self.assertEqual(M.cadence156(2.4,None),2.4)
        self.assertLessEqual(M.cadence156(2.4,NS(pressure=True)),3.5)
        self.assertGreater(M.cadence156(1.25,NS(pressure=True)),1.25)
    def test_cpu_limits(self):
        p=M.performance_profile()
        self.assertIn(p.inter*p.intra,(1,2))
        with patch.object(M,'logical_cpu_count',return_value=16),patch.object(M,'physical_cpu_count',return_value=8):
            self.assertLessEqual(M.turbo_profile(NS(mode='Auto',playing=True)),2)
            self.assertEqual(M._thread_budget('Auto',False,True),1)
    def test_index_reuse(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as home:
            q=NS(home=Path(home),shutdown=threading.Event(),busy_answer=False)
            rows=[('Nova','Atlas','A')]
            with patch.object(M,'q_knowledge_rows',return_value=rows):
                def build():
                    M.q_build_knowledge(q,{'records':{}})
                    with M.contextlib.closing(sqlite3.connect(Path(home)/'atlas_knowledge.sqlite')) as db:
                        return db.execute('SELECT body FROM knowledge').fetchall()
                self.assertEqual(build(),[('A',)])
                p=Path(home)/'atlas_knowledge.sqlite'
                stamp=p.stat().st_mtime_ns
                self.assertEqual(build(),[('A',)])
                self.assertEqual(stamp,p.stat().st_mtime_ns)
                rows[0]=('Nova','Atlas','B')
                self.assertEqual(build(),[('B',)])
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
            v.request+=1
            res=fn(lambda:False)
            tag,i,cb,pair,err=v.events.get_nowait();self.assertEqual((tag,i),(3,0))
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
        old=b'"""Warframe Market Assistant 15.9.2 test"""\nx=1\n'
        new=old.replace(b'15.9.2',b'15.9.3')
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
    def boot_scenario(self,outcomes,retry=False,fail_launch=False):
        root=Mock();callbacks=[];controls={}
        root.after.side_effect=lambda n,fn:callbacks.append(fn)
        def loop():
            for _ in range(50):
                if callbacks:callbacks.pop(0)()
                elif retry and check.call_count==1:controls['Réessayer']()
                else:break
        root.mainloop.side_effect=loop
        def button(*a,**kw):
            controls[kw['text']]=kw['command'];return Mock()
        with patch.object(M.tk,'Tk',return_value=root),patch.object(M.tk,'Frame'),patch.object(M.tk,'Button',side_effect=button),patch.object(M,'splash152',return_value=Mock()),patch.object(M,'center152'),patch.object(M.threading,'Thread',side_effect=lambda target,daemon:NS(start=target)),patch.object(M,'check152',side_effect=outcomes) as check,patch.object(M.subprocess,'Popen',side_effect=OSError() if fail_launch else None) as child,patch.object(M.sys,'argv',['WMA','--wma-updated']):
            try:M.boot152(qa.APP);opened=True
            except SystemExit:opened=False
            return opened,check.call_count,child.call_count
    def test_gate_offline(self):
        self.assertEqual(self.boot_scenario([TimeoutError()]),(False,1,0))
    def test_gate_retry(self):
        self.assertEqual(self.boot_scenario([TimeoutError(),'current'],True),(True,2,0))
    def test_gate_relaunch(self):
        self.assertEqual(self.boot_scenario(['installed']),(False,1,1))
    def test_gate_relaunch_error(self):
        self.assertEqual(self.boot_scenario(['installed'],fail_launch=True),(False,1,1))
    def test_gate_same(self):
        M.history_path().with_name('pause_updates.flag').touch()
        self.assertEqual(self.boot_scenario(['current']),(True,1,0))
    def test_reject_same_version_bad_signature(self):
        data=(qa.HERE/'canal/canal.bin').read_bytes()
        with self.assertRaisesRegex(ValueError,'Signature'):M.check152(qa.APP,lambda *a:bytes([data[0]^1])+data[1:])
    def test_reject_modified(self):
        data=(qa.HERE/'canal/canal.bin').read_bytes()
        path=Path(tmp.name)/'modified.pyw';path.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError,'diffère'):M.check152(path,lambda *a:data)
        with patch.object(M,'VERSION151',(99,0,0)):
            with self.assertRaisesRegex(ValueError,'antérieure'):M.check152(path,lambda *a:data)
    def test_auto152(self):
        from publier import publish
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        key=Ed25519PrivateKey.generate()
        cfg=dict(url='https://example.org/canal',key=key.public_key().public_bytes_raw().hex())
        folder=Path(tmp.name)/'auto'
        old=b'"""Warframe Market Assistant 15.9.2 test"""\nx=1\n'
        new=old.replace(b'15.9.2',b'15.9.3')
        target=Path(tmp.name)/'auto.pyw';target.write_bytes(old)
        def read(url,limit):return (folder/url.split('/')[-1]).read_bytes()
        publish(folder,old,[],key)
        self.assertEqual('current',M.check152(target,read,cfg=cfg))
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
        self.assertEqual('current',M.check152(qa.APP,lambda *a:data))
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
    def test_storage_shared_ow(self):
        plan={'ow':(200,1000),'aleca':(3,250)}
        self.assertEqual(M.total153(plan,['ow','aleca'],2000),(203,1250,750))
        self.assertEqual(M.total153(plan,['aleca'],2000),(203,1250,750))
        self.assertEqual(M.total153(plan,[],2000),(0,0,2000))
    def test_storage_shared_gpu(self):
        plan={'gpu':(25,85),'ocr':(100,310)}
        self.assertEqual(M.total153(plan,{'gpu','ocr'},300),(125,395,-95))
        self.assertEqual(M.total153(plan,{'gpu'},None),(125,395,None))
        self.assertEqual(M.total153(plan,{'ocr'},500),(100,310,190))
    def test_storage_partial_q(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.object(M,'QBASE',('m','n')),patch.dict(M.QFILES,{'m':(50,''),'n':(10,'')}),patch.object(M,'q_pack',return_value=None):
            p=Path(d);(p/'m.part').write_bytes(b'z'*15);(p/'n').write_bytes(b'z'*10)
            q=NS(home=p,asset=lambda n:p/n,mode='Auto',semantic=False,cuda=False,wheel=None)
            self.assertEqual(M.qcost153(q),(35,35))
            with patch.object(M,'q_pack',return_value=p):self.assertEqual(M.qcost153(q),(0,50))
    def test_storage_selection(self):
        data={'fr':(105000000,240000000),'ocr':(100000000,310000000)}
        with patch.object(M,'tk') as tk,patch.object(M,'models153',return_value=data),patch.object(M.shutil,'disk_usage',return_value=NS(free=1000000000)),patch.object(M.threading,'Thread'):
            flags={}
            def makevar(**kw):
                state=NS(value=False);state.set=lambda value:setattr(state,'value',value);state.get=lambda:state.value
                return state
            tk.BooleanVar.side_effect=makevar
            attach,sync,preview=M.space153(Mock(),Mock())
            attach('fr',Mock());attach('ocr',Mock());sync()
            preview('fr');preview('ocr')
            self.assertTrue(any('450,0 Mo' in str(c) for c in tk.Label.return_value.config.call_args_list))
            tk.Checkbutton.call_args.kwargs['variable'].set(False)
            tk.Checkbutton.call_args.kwargs['command']()
            self.assertTrue(any('760,0 Mo' in str(c) for c in tk.Label.return_value.config.call_args_list))
    def test_lumen_installed_portable_and_home(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.object(M,'QBASE',('m','n')),patch.dict(M.QFILES,{'m':(50,''),'n':(10,'')}):
            root=Path(d)/'data';home=root/'LumenAI';home.mkdir(parents=True)
            folder=Path(d)/'apps'/'LumenAI';folder.mkdir(parents=True)
            q=NS(home=home,portable=folder,cuda=False,wheel=None,mode='Auto',semantic=False)
            q.asset=lambda n:M.QLocal.asset(q,n)
            (folder.parent/'m').write_bytes(b'x'*50);(home/'n').write_bytes(b'x'*10)
            (folder/'wiki.sqlite').write_bytes(b'x'*21);(root/'Lumen_Conversations.sqlite').write_bytes(b'x'*8)
            (root/'other').write_bytes(b'x'*3);(folder.parent/'unrelated').write_bytes(b'x'*100)
            self.assertEqual(M.lumen_space154(root,q),(92,89))
            self.assertEqual(M.lumen_plan154(q),(0,0,60,0))
            self.assertTrue(M.ready154('ai',{},q))
            (home/'n').unlink();(home/'n.part').write_bytes(b'123')
            self.assertEqual(M.lumen_plan154(q),(7,7,60,1))
            self.assertFalse(M.ready154('ai',{},q))
    def test_local_pack(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.object(M,'QBASE',('m',)),patch.dict(M.QFILES,{'m':(50,'')}),patch.object(M,'QPARTS',[('archive',10,'')]):
            p=Path(d);(p/'archive').write_bytes(b'x'*10)
            q=NS(home=p,portable=p/'LumenAI',cuda=False,semantic=False,wheel=None,mode='Auto',asset=lambda n:p/n)
            self.assertEqual(M.lumen_plan154(q),(0,50,50,1))
            self.assertEqual(M.lumen_space154(p,q),(10,10))
            self.assertFalse(M.ready154('ai',{},q))
    @patch.object(M,'modern159',lambda:False)
    def test_ocr_installed(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.object(M,'dir15',return_value=Path(d)):
            for name in ('rapidocr_onnxruntime','onnxruntime','numpy','cv2'):
                self.assertFalse(M.installed15())
                f=Path(d)/name;f.mkdir();(f/'__init__.py').touch()
            self.assertTrue(M.installed15())
    def test_webview_detection(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.dict(os.environ,{'ProgramFiles':d},clear=True):
            f=Path(d)/'Microsoft/EdgeWebView/Application/123';f.mkdir(parents=True)
            self.assertFalse(M.web154());(f/'msedgewebview2.exe').touch()
            self.assertTrue(M.web154())
    def test_aleca_detection(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.dict(os.environ,{'LOCALAPPDATA':d},clear=True):
            f=Path(d)/'Overwolf/Extensions/afmcagbpgggkpdkokjhjkllpegnadmkignlonpjm/123';f.mkdir(parents=True)
            self.assertFalse(M.aleca154());(f/'manifest.json').touch()
            self.assertTrue(M.aleca154())
    def test_hide_detected(self):
        data={'fr':(0,0),'ow':(0,0),'aleca':(3,4),'web':(0,0),'ocr':(0,0)}
        with patch.object(M,'tk') as tk,patch.object(M,'models153',return_value=data),patch.object(M.shutil,'disk_usage',return_value=NS(free=1000000000)),patch.object(M.threading,'Thread'):
            attach,sync,preview=M.space153(NS(qengine=None),Mock())
            bars={k:Mock() for k in data}
            for k,bar in bars.items():attach(k,bar)
            sync()
            for k in ('fr','ow','web'):
                bars[k].pack_forget.assert_called_once();self.assertFalse(preview(k))
            for k in ('aleca','ocr'):
                bars[k].pack_forget.assert_not_called();self.assertTrue(preview(k))
    def test_lumen_size_profile(self):
        q=NS(cuda=False,semantic=True,wheel=None,mode='Auto',home=Path(tmp.name),portable=Path(tmp.name),asset=lambda n:Path(tmp.name)/n)
        base=M.lumen_plan154(q);q.cuda=True;gpu=M.lumen_plan154(q)
        self.assertEqual(gpu[2]-base[2],sum(s[0] for s in M.QCUDAFILES.values()))
        print('Pack Lumen en octets, sans puis avec CUDA',base[2],gpu[2])
    def test_partial_disk_with_archive(self):
        import zipfile,hashlib
        with tempfile.TemporaryDirectory(dir=tmp.name) as d:
            p=Path(d);payload=b'x'*50
            with zipfile.ZipFile(p/'pack','w') as archive:
                archive.writestr('LumenAI/m',payload)
                for name in ('NOTICE.txt','LICENSE-llama.txt','LICENSE-Qwen.txt'):archive.writestr('LumenAI/'+name,b'')
            package=(p/'pack').read_bytes()
            (p/'m.part').write_bytes(payload[:15])
            q=NS(home=p,portable=p/'portable',mode='Auto',semantic=False,cuda=False,wheel=None,asset=lambda n:p/n,
                 missing=lambda:['m'],note=lambda s:None,shutdown=threading.Event(),pause_load=threading.Event())
            with patch.object(M,'QBASE',('m',)),patch.dict(M.QFILES,{'m':(50,hashlib.sha256(payload).hexdigest())}),patch.object(M,'QPARTS',[('pack',len(package),hashlib.sha256(package).hexdigest())]):
                before=M.folders153(p)
                net,need=M.qcost153(q)
                M.q_install(q,p)
                self.assertEqual(net,0)
                self.assertEqual((p/'m').read_bytes(),payload)
                self.assertEqual(M.folders153(p)-before,need)
    def test_prepare_first_run(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.object(M,'history_path',return_value=Path(d)/'sales.db') as path:
            M.essentials154(Mock())
            with M.contextlib.closing(sqlite3.connect(path())) as db:
                db.execute("INSERT INTO sales(id,total) VALUES('sample',42)");db.commit()
            M.essentials154(Mock())
            with M.contextlib.closing(sqlite3.connect(path())) as db:
                self.assertEqual(db.execute('SELECT total FROM sales').fetchall(),[(42,)])
    def test_block_damaged_database(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as d,patch.object(M,'history_path',return_value=Path(d)/'bad.db') as path:
            path().write_bytes(b'damaged file')
            self.assertEqual(self.boot_scenario(['current']),(False,1,0))
            self.assertEqual(path().read_bytes(),b'damaged file')
    def test_block_permissions(self):
        with patch.object(tempfile,'TemporaryFile',side_effect=PermissionError()):
            self.assertEqual(self.boot_scenario(['current']),(False,1,0))
    def test_installed_defers_init(self):
        with patch.object(M,'essentials154') as prepare:
            self.assertEqual(self.boot_scenario(['installed']),(False,1,1))
            prepare.assert_not_called()
    def test_block_missing_verifier(self):
        with patch.object(M,'fetch152'),patch('importlib.util.find_spec',return_value=None),patch.object(M,'install15',side_effect=ValueError('indisponible')) as install:
            with self.assertRaises(ValueError):M.check152(qa.APP,lambda *a:b'')
            install.assert_called_once_with('cryptography')
    def test_signed(self):
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        key=Ed25519PrivateKey.generate();pub=key.public_key().public_bytes_raw().hex()
        old=b'"""Warframe Market Assistant 15.9.2 test"""\nx=1\n'
        new=old.replace(b'15.9.2',b'15.9.3')
        packet=make(old,new,key)
        self.assertEqual(M.verify15(packet,pub,old),(new,'15.9.3'))
        with self.assertRaises(ValueError):M.verify15(packet+b'!',pub,old)
        with self.assertRaises(ValueError):M.verify15(packet,pub,new)
        with self.assertRaises(ValueError):M.verify15(packet,'00'*32,old)
        p=Path(tmp.name)/'app.pyw';p.write_bytes(old)
        M.replace15(p,old,new);self.assertEqual(p.read_bytes(),new)
        M.restore15(p);self.assertEqual(p.read_bytes(),old)
        p.with_suffix('.pyw.bak').write_bytes(b'bad')
        with self.assertRaises(ValueError):M.restore15(p)
    @unittest.skipUnless(os.environ.get('WMA_OCR_LOCAL_APPROVED')=='1','Moteur OCR externe facultatif')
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
