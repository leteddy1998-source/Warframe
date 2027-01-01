#!/usr/bin/env python3
"""Banc de non-régression WMA : données entièrement fictives, aucune connexion externe.

Usage : python test_hors_ligne.py [chemin_vers_application.pyw]
Pillow est facultatif ; les tests de pixels sont ignorés s'il est absent.
Le script ne lance pas l'application graphique, les installateurs ou le jeu.
"""
from pathlib import Path
import base64, ctypes, gzip, hashlib, http.server, importlib.machinery
import importlib.util, io, json, os, queue, socket, sqlite3, struct, subprocess
import sys, tempfile, threading, time, unittest, urllib.error, zlib
from types import SimpleNamespace
from unittest.mock import patch, Mock

HERE = Path(__file__).resolve().parent
APP = Path(sys.argv.pop(1)).resolve() if len(sys.argv)>1 and not sys.argv[1].startswith('-') else HERE/'Warframe.pyw'
M = None
SANDBOX = None

def blocked(*args, **kwargs):
    raise AssertionError('Accès externe ou lancement de programme interdit par le banc de tests.')

def load_app():
    sys.dont_write_bytecode=True
    loader=importlib.machinery.SourceFileLoader('wma_qa',str(APP))
    spec=importlib.util.spec_from_loader(loader.name,loader)
    module=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=module
    loader.exec_module(module)
    return module

def order(oid='test-1',**kw):
    return dict(id=oid,itemId='item-fictif',type='sell',platinum=15,
                quantity=4,visible=True,**kw)

class Transport(unittest.TestCase):
    def test_import_client(self):
        c=M.Client()
        self.assertFalse(c.sync_ok)
        self.assertEqual(c.token,'')
        self.assertEqual(c.sync_rows,[])
    def test_json_identity(self):
        self.assertEqual(M.decode_market_response(b'{"data":[]}',{},'Test'),{'data':[]})
    def test_gzip_and_deflate(self):
        for method,raw in [('gzip',gzip.compress(b'{"data":[]}')),('deflate',zlib.compress(b'{"data":[]}'))]:
            with self.subTest(method=method):
                self.assertEqual(M.decode_market_response(raw,{'Content-Encoding':method},'Test'),{'data':[]})
    def test_bad_json_html_encoding(self):
        for raw,headers,kind in [(b'<html/>',{},'html'),(b'{',{},'json'),(b'[]',{},'format'),(b'bad',{'Content-Encoding':'gzip'},'encoding'),(b'{}',{'Content-Encoding':'br'},'encoding')]:
            with self.subTest(kind=kind),self.assertRaises(M.MarketTransportError) as cm:
                M.decode_market_response(raw,headers,'Test')
            self.assertEqual(cm.exception.kind,kind)
    def test_nan_rejected(self):
        with self.assertRaises(M.MarketTransportError):
            M.decode_market_response(b'{"data":NaN}',{},'Test')
    def test_size_bound(self):
        with patch.object(M,'MAX_MARKET_BODY',32):
            for raw,headers in [(b'x'*33,{}),(gzip.compress(b'x'*100),{'Content-Encoding':'gzip'})]:
                with self.subTest(headers=headers),self.assertRaises(M.MarketTransportError) as cm:
                    M.decode_market_response(raw,headers,'Test')
                self.assertEqual(cm.exception.kind,'size')
    def test_public_read_fake(self):
        c=M.Client();c._read_market=Mock(return_value=(b'{"data":[{"id":"test","slug":"item-fictif"}]}',{},200))
        with patch.object(M.time,'sleep'):
            self.assertEqual(c.catalogue()[0]['slug'],'item-fictif')
        self.assertTrue(c.public_ok)
        self.assertEqual(c._read_market.call_args.args[0].get_method(),'GET')
    def test_403_no_fallback(self):
        c=M.Client();c._read_market=Mock(side_effect=urllib.error.HTTPError('https://example.invalid/',403,'forbidden',{},None))
        with patch.object(M.time,'sleep'),self.assertRaises(M.MarketError):
            c.catalogue()
        self.assertEqual(c._read_market.call_count,1)
        self.assertFalse(c.public_ok)
    def test_429_blocks_other_routes(self):
        c=M.Client();c._read_market=Mock(side_effect=urllib.error.HTTPError('https://example.invalid/',429,'limited',{'Retry-After':'90'},None))
        with patch.object(M.time,'sleep'):
            with self.assertRaises(M.MarketError):c.get('items')
            self.assertGreater(c.api_block_until,time.monotonic()+80)
            with self.assertRaises(M.MarketError):c.get('items')
        self.assertEqual(c._read_market.call_count,1)
    def test_unsynced_write_blocks_before_transport(self):
        c=M.Client();c.call=Mock(side_effect=AssertionError('transport ne doit pas être appelé'))
        with self.assertRaises(M.MarketError):c.write('order','POST',{})
        c.call.assert_not_called()
    def test_orders_shapes(self):
        a=M.normalize_orders([order()])
        b=M.normalize_orders({'buy_orders':[],'sell_orders':[order()]})
        self.assertEqual(M.order_signature(a),M.order_signature(b))
    def test_orders_legacy_malformed_not_empty(self):
        with self.assertRaises(M.MarketError):
            M.normalize_orders({'buy_orders':[None],'sell_orders':[]})
    def test_bad_nested_order(self):
        o=order();o['item']={'en':'incorrect'}
        with self.assertRaises(M.MarketError):M.normalize_orders([o])
    def test_duplicate_conflict(self):
        a=order();b={**a,'quantity':5}
        with self.assertRaises(M.MarketError):M.normalize_orders([a,b])
    def test_integer_validation(self):
        for value in (True,'-2','1.2','9'*5000):
            with self.subTest(size=len(str(value))),self.assertRaises(M.MarketError):M.bounded(value,1,100)
        self.assertEqual(M.bounded(' 8 ',1,9),8)
    def test_checked_order_stale_never_calls_transport(self):
        c=M.Client();c.own_orders=Mock(return_value=[{**order(),'quantity':5}]);c.call=Mock(side_effect=AssertionError('pas de transport'))
        with self.assertRaises(M.MarketError):c.checked_order(order())
        c.call.assert_not_called()
    def test_fake_create_missing_id_no_retry(self):
        c=M.Client();c.create_checked=Mock(return_value={});c.sync_orders=Mock()
        result=c.create_verified({'itemId':'test'})
        self.assertFalse(result['confirmed']);c.create_checked.assert_called_once();c.sync_orders.assert_not_called()
    def test_simulation_acknowledgement_uncertain(self):
        c=M.Client();c.create_checked=Mock(return_value={'id':'test-1'});c.sync_orders=Mock(side_effect=M.MarketError('simulation indisponible'))
        result=c.create_verified(order())
        self.assertFalse(result['confirmed']);self.assertFalse(c.sync_ok);c.create_checked.assert_called_once()
    def test_quota(self):
        self.assertGreater(M.contract_action_wait([95,96,97,98,99,90,91,92,93,94],100,2),0)
        self.assertEqual(M.contract_action_wait([0.0],100,2),0)

class Browser(unittest.TestCase):
    def test_navigation_allowed(self):
        for fn,good,bad in [
            (M.wiki_navigation_allowed,'https://fr.wiki.warframe.com/','https://wiki.warframe.com.example.invalid/'),
            (M.overframe_allowed,'https://overframe.gg/','https://evil.overframe.gg/'),
            (M.market_contract_navigation_allowed,'https://warframe.market/','https://warframe.market.example.invalid/')]:
            with self.subTest(good=good):
                self.assertTrue(fn(good))
                for url in (bad,good.replace('https','http'),good.replace('://','://user:pass@'),good.rstrip('/')+':444/','file:///c:/temp','javascript:alert(1)',None):
                    self.assertFalse(fn(url),repr(url))
    def test_navigation_reject_ambiguous_raw_characters(self):
        for fn,good in [(M.wiki_navigation_allowed,'https://fr.wiki.warframe.com/'),(M.overframe_allowed,'https://overframe.gg/'),(M.market_contract_navigation_allowed,'https://warframe.market/')]:
            for url in (' '+good,good+'a\nb',good+'a\\b'):
                with self.subTest(url=repr(url)):
                    self.assertFalse(fn(url))
    def test_loader_hash_and_repair_each_arch(self):
        with tempfile.TemporaryDirectory(dir=SANDBOX) as d:
            for arch,(digest,_) in M.WIKI_LOADER_ASSETS.items():
                with self.subTest(arch=arch):
                    p=M.wiki_loader_file(d,arch);self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),digest)
                    self.assertTrue(p.read_bytes().startswith(b'MZ'))
                    p.write_bytes(b'corrupt')
                    self.assertEqual(hashlib.sha256(M.wiki_loader_file(d,arch).read_bytes()).hexdigest(),digest)
    def test_browser_pending_navigation_and_block(self):
        for cls,good in [(M.WikiWebView2,'https://fr.wiki.warframe.com/'),(M.OverframeWebView2,'https://overframe.gg/'),(M.MarketContractWebView2,'https://warframe.market/')]:
            w=cls(Mock(),Mock(),Mock(),Mock(),Mock(),Mock());w.ct=ctypes;w.web=1;w.call=Mock();w.navigation_ready=False
            w.navigate(good);self.assertEqual(w.initial_url,good);w.call.assert_not_called()
            w.navigation_ready=True;w.navigate('https://example.invalid');w.call.assert_not_called()
            w.navigate(good);w.call.assert_called_once()
    def test_browser_navigation_callback_denies(self):
        w=M.WikiWebView2(Mock(),Mock(),Mock(),Mock(),Mock(),Mock());w.ct=ctypes
        w.get_string=Mock(return_value='https://example.invalid');w.call=Mock()
        w.navigation_start(None,123)
        self.assertEqual(w.call.call_args.args[1],8)
        self.assertEqual(w.call.call_args.args[-1],1)
    def test_com_callback_release(self):
        fn=Mock();h=M.WikiComHandler(ctypes,'00000000-0000-0000-C000-000000000046',fn)
        self.assertIn(h.address,M._WIKI_COM_CALLBACKS)
        self.assertEqual(h.functions[3](h.address,0,0),0);fn.assert_called_once()
        h.release_owner();self.assertNotIn(h.address,M._WIKI_COM_CALLBACKS)

class Stock(unittest.TestCase):
    PATH='/Lotus/Fictif/A'
    OTHER='/Lotus/Fictif/B'
    def test_stock_validate(self):
        self.assertEqual(M.v12_stock([[self.PATH,3,'MiscItems']]),{self.PATH:(3,'MiscItems')})
    def test_stock_invalid(self):
        for case in ([],[['/Lotus/../bad',1,'MiscItems']],[[self.PATH,True,'Recipes']],[[self.PATH,2,'unknown']],[[self.PATH,0,'Recipes']]):
            with self.subTest(case=case),self.assertRaises(ValueError):M.v12_stock(case)
    def test_stock_only_duplicates_rejected(self):
        with self.assertRaises(ValueError):M.v12_stock([[self.PATH,1,'MiscItems'],[self.PATH,2,'Recipes']])
    def test_mapping_unique_and_ambiguous(self):
        items={'part':{'id':'test','slug':'part'}}
        index={self.PATH:{'market_links':['part']},self.OTHER:{'market_links':['part']}}
        self.assertEqual(M.v12_map({self.PATH:(5,'MiscItems')},index,items),{'part':5})
        self.assertEqual(M.v12_map({self.PATH:(5,'MiscItems'),self.OTHER:(3,'MiscItems')},index,items),{})
    def test_fusion_requires_header(self):
        self.assertEqual(M.fusion_inventory(['Objet Fictif x 2'],{'objetfictif':'a'}),{})
        self.assertEqual(M.fusion_inventory(['Inventaire','Objet Fictif x 2'],{'objetfictif':'a'}),{'a':2})
    def test_fusion_conflicting_inline_counts(self):
        self.assertEqual(M.fusion_inventory(['Inventaire','Objet Fictif x 2','Objet Fictif (3)'],{'objetfictif':'a'}),{})
    @staticmethod
    def row(t,x,y,w=100,h=20):
        return {'text':t,'x':x,'y':y,'boxes':[[x,y,w,h]]}
    def test_spatial_inventory(self):
        rows=[self.row('Inventaire',0,0),self.row('Objet Fictif',10,40),self.row('x4',112,40,20)]
        self.assertEqual(M.origin_inventory(rows,{'objetfictif':'a'}),{'a':4})
    def test_spatial_does_not_restore_conflicting_inline(self):
        rows=[self.row('Inventaire',0,0),self.row('Objet Fictif',10,40),self.row('x4',112,40,20),
              self.row('Objet Fictif (2)',0,90),self.row('Objet Fictif (3)',0,120)]
        self.assertEqual(M.origin_inventory(rows,{'objetfictif':'a'}),{})
    def test_invalid_ocr_row_ignored(self):
        rows=[None,self.row('Inventaire',0,0),self.row('Objet Fictif',10,40),self.row('x4',112,40,20)]
        self.assertEqual(M.origin_inventory(rows,{'objetfictif':'a'}),{'a':4})
    def test_relic_binary_parser(self):
        raw=struct.pack('<I',1)+struct.pack('<BB3sI',0,0,b'A1\0',3)
        self.assertEqual(M.fusion_relics(raw),{('Lith A1','Intacte'):3})
        self.assertEqual(M.fusion_relics(json.dumps(base64.b64encode(raw).decode()).encode()),M.fusion_relics(raw))
        with self.assertRaises(ValueError):M.fusion_relics(raw[:-1])

class Journal(unittest.TestCase):
    def test_log_parsing(self):
        self.assertEqual(M.wf_event(b'12.4 Script [Info]: ChatRedux::AddTab: Adding tab with channel name: FTestUser to index 1',False),('TestUser',12,'tab',''))
        outgoing=b'13 Net [Info]: IRC out: PRIVMSG TestUser :Bonjour'
        self.assertIsNone(M.wf_event(outgoing,False))
        self.assertEqual(M.wf_event(outgoing,True),('TestUser',13,'out','Bonjour'))
        self.assertIsNone(M.wf_event(b'13 Net [Info]: IRC out: PRIVMSG TestUser :password fictif',True))
    def test_fake_log_incremental_no_duplicates_partial_line(self):
        with tempfile.TemporaryDirectory(dir=SANDBOX) as d:
            db=Path(d)/'db.sqlite';log=Path(d)/'fake.log';M.wf_init(db,'test-owner')
            prefix=b'12 Script [Info]: ChatRedux::AddTab: Adding tab with channel name: FTestUser'
            log.write_bytes(prefix)
            self.assertEqual(M.wf_scan(db,'test-owner',log),(0,False))
            with log.open('ab') as f:f.write(b'\n')
            self.assertEqual(M.wf_scan(db,'test-owner',log),(1,False))
            self.assertEqual(M.wf_scan(db,'test-owner',log),(0,False))
            with sqlite3.connect(db) as cn:self.assertEqual(cn.execute('SELECT player FROM wf_events').fetchall(),[('TestUser',)])
    def test_log_disabled(self):
        with tempfile.TemporaryDirectory(dir=SANDBOX) as d:
            db=Path(d)/'db.sqlite';M.wf_init(db,'test-owner')
            with sqlite3.connect(db) as cn:cn.execute("UPDATE wf_reader SET enabled=0 WHERE owner='test-owner'")
            self.assertEqual(M.wf_scan(db,'test-owner',Path(d)/'absent'),(0,False))
    def test_chat_line(self):
        self.assertEqual(M.chat_line('[12:34] [TestUser]: Bonjour'),('TestUser','Bonjour'))
        self.assertEqual(M.chat_line('System: Bonjour')[0],'')
    def test_ocr_reserved_not_reintroduced(self):
        row={'text':'System: Bonjour','boxes':[[0,0,10,10]],'x':0,'y':0}
        with patch.object(M,'chat_pink',return_value=True):
            self.assertEqual(M.chat_extract([row],(0,0,100,100),None),(None,''))
    def test_ocr_missing_coordinates_safe(self):
        row={'text':'TestUser: Bonjour','boxes':[[10,20,10,10]]}
        with patch.object(M,'chat_pink',return_value=True):
            _,text=M.chat_extract([row],(0,0,100,100),None)
        self.assertEqual(text,'TestUser: Bonjour')
    def test_ocr_color_pixels(self):
        try:from PIL import Image
        except ImportError:self.skipTest('Pillow absent')
        for color,expected in [((240,80,220),True),((240,240,240),False),((10,10,10),False)]:
            im=Image.new('RGB',(60,20),color)
            self.assertEqual(M.chat_pink(im,{'boxes':[[0,0,60,20]]}),expected)
    def test_journal_owner_profiles_differ(self):
        a=SimpleNamespace(api=SimpleNamespace(token='FAKE',user_id='one'))
        b=SimpleNamespace(api=SimpleNamespace(token='FAKE',user_id='two'))
        self.assertNotEqual(M.recall_owner(a),M.recall_owner(b))

class FakeServer:
    def __init__(self,address,handler):self.address=address;self.handler=handler
    def handle_request(self):raise AssertionError('server should never listen')
    def server_close(self):pass

class Bridge(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=SANDBOX)
        self.addCleanup(self.tmp.cleanup)
        self.folder=Path(self.tmp.name)
        with patch.object(http.server,'HTTPServer',FakeServer),patch.object(M.threading,'Thread'):
            self.b=M.LumenGEP(self.folder)
        self.auth=(self.folder/'pair.txt').read_text()[:64]
    def request(self,payload,path='/',auth=True):
        if auth:payload={'auth':self.auth,**payload}
        raw=json.dumps(payload).encode()
        h=object.__new__(self.b.server.handler)
        h.path=path;h.headers={'Content-Length':str(len(raw))};h.rfile=io.BytesIO(raw);h.reply=Mock()
        h.do_POST()
        return h.reply.call_args.args[0]
    def test_manifest_and_local_address(self):
        self.assertEqual(self.b.server.address,('127.0.0.1',48954))
        data=json.loads((self.folder/'manifest.json').read_text())
        self.assertIn('GameInfo',data['permissions'])
        js=(self.folder/'bridge.js').read_text()
        self.assertNotIn('__AUTH__',js);self.assertNotIn('__PROOF__',js)
    def test_auth_and_path(self):
        self.assertEqual(self.request({'state':'live'},auth=False),403)
        self.assertEqual(self.request({'state':'live'},path='/wrong'),400)
        self.assertEqual(self.request({'state':'live'}),200)
        self.assertTrue(self.b.live)
    def test_stock_disabled_then_enabled(self):
        data={'stock':[['/Lotus/Fictif/A',2,'MiscItems']]}
        self.assertEqual(self.request(data),403)
        self.b.share=True
        self.assertEqual(self.request(data),200)
        self.assertEqual(self.b.pending,{'/Lotus/Fictif/A':(2,'MiscItems')})
    def test_malformed_stock_clears_pending(self):
        self.b.share=True
        self.assertEqual(self.request({'stock':[['/Lotus/Fictif/A',2,'MiscItems']]}),200)
        self.assertEqual(self.request({'stock':[]}),400)
        self.assertIsNone(self.b.pending)
    def test_highlight_traversal_rejected(self):
        self.b.share=True
        self.assertEqual(self.request({'highlight':'/Lotus/../fictif'}),400)
    def test_drain_known_contact_only(self):
        self.request({'player':'TestUser','body':'Bonjour'})
        self.request({'player':'Unknown','body':'Bonjour'})
        self.request({'player':'Myself','body':'Bonjour'})
        app=SimpleNamespace(api=SimpleNamespace(user='Myself'))
        j=SimpleNamespace(a=app,contacts=[('TestUser',),('Myself',)],append_lines=Mock())
        self.b.drain(j)
        j.append_lines.assert_called_once_with([('TestUser','Bonjour')],'gep')
        self.assertEqual([x[1] for x in self.b.wait],['Unknown'])
    def test_secret_text_rejected(self):
        self.assertEqual(self.request({'player':'TestUser','body':'password exemple'}),400)
        self.assertTrue(self.b.inbox.empty())

class GPU(unittest.TestCase):
    def test_device_parser_cuda_vulkan(self):
        for engine in ('CUDA','Vulkan'):
            s=f'{engine}0: AMD Exemple (1000 MiB, 500 MiB free)\n{engine}1: NVIDIA Exemple (8000 MiB, 4000 MiB free)\nother'
            self.assertEqual(M._gpu_devices(s,engine)[0],(engine+'1','NVIDIA Exemple',4000,8000))
    def test_gpu_invalid_memory_ignored(self):
        self.assertEqual(M._gpu_devices('CUDA0: GPU (100 MiB, 200 MiB free)','CUDA'),[])
    def test_gpu_probe_success_or_failure(self):
        exe=Path(SANDBOX)/'fake.exe'
        with patch.object(M.subprocess,'run',return_value=SimpleNamespace(stdout=b'CUDA0: GPU (8000 MiB, 4000 MiB free)',returncode=0)):
            self.assertEqual(M._gpu_probe(exe,'CUDA',{})[0],'CUDA0')
        with patch.object(M.subprocess,'run',return_value=SimpleNamespace(stdout=b'no GPU',returncode=1)):
            with self.assertRaises(RuntimeError):M._gpu_probe(exe,'CUDA',{})
    def test_gpu_offload_log(self):
        result=[];event=threading.Event()
        M._gpu_watch(io.BytesIO(b'info\noffloaded 10/20 layers to GPU\n'),result,event)
        self.assertTrue(event.is_set());self.assertEqual(result,[(10,20)])
    def test_performance_profile_bounds(self):
        for mem in (1,3,7,12,24):
            p=M.choose_performance_profile(16,8,32*M.GIB,mem*M.GIB)
            self.assertLessEqual(p.inter*p.intra,7);self.assertGreater(p.art_bytes,0)

class Extra(unittest.TestCase):
    def test_resize_before_show(self):
        w=M.WikiWebView2(Mock(),Mock(),Mock(),Mock(),Mock(),Mock())
        events=[];w.controller=1;w.ct=ctypes
        w.resize=lambda:events.append('resize')
        w.call=lambda *args:events.append(args[-1])
        w.set_visible(True);w.set_visible(False);w.closed=True;w.set_visible(True)
        self.assertEqual(events,['resize',1,0])
    def test_gpu_zero_then_valid(self):
        result=[];e=threading.Event()
        M._gpu_watch(io.BytesIO(b'offloaded 0/10 layers to GPU\noffloaded 8/10 layers to GPU\n'),result,e)
        self.assertEqual(result,[(8,10)])
    def test_gpu_selection(self):
        self.assertEqual(M._gpu_devices('Vulkan0: NVIDIA A (8000 MiB, 0 MiB free)\nVulkan1: AMD B (8000 MiB, 7000 MiB free)','Vulkan')[0][0],'Vulkan1')
    def test_fallback_cpu(self):
        q=M.QLocal.__new__(M.QLocal)
        q.process=None;q.mode='Auto';q.cuda=True;q.home=Path(SANDBOX);q.shutdown=threading.Event()
        q.verify=Mock(return_value='model');q.missing=lambda:[M.QVISION];q.unpack=lambda x:x
        calls=[]
        def launch(exe,model,vision,engine,abort):
            calls.append(engine)
            if engine!='CPU':raise RuntimeError('test')
        q.launch=launch
        with patch.object(M,'_llog'):q.ensure(threading.Event())
        self.assertEqual(calls,['CUDA','Vulkan','CPU'])

class NavigationV14(unittest.TestCase):
    def test_sidebar_destinations(self):
        a=Mock();clicked=[]
        def button(parent,label,fn):
            w=Mock();w.invoke=fn;return w
        a.button=button;a.show=clicked.append
        with patch.object(M.tk,'PhotoImage',return_value=Mock()):M.v14_sidebar(a,Mock())
        for b in a.nav.values():b.invoke()
        self.assertEqual(clicked,['ATLAS','Origin','Messages','Acheter','Vendre','Rivens dévoilés','Stock','Suivi des ventes','Mes enchères','PROFITS'])
    def test_skip_french(self):
        a=M.App.__new__(M.App);a.installing_french=False;a.local_french=Mock();a.root=Mock()
        a.local_french.ready.return_value=False
        with patch.object(M.messagebox,'askyesno',return_value=False),patch.object(M.threading,'Thread') as t:
            a.install_local_french();a.start_local_french();t.assert_not_called()
    def test_start_hidden(self):
        with tempfile.TemporaryDirectory(dir=HERE) as d,patch.object(M.history_path.__globals__['os'],'environ',{'LOCALAPPDATA':d}),patch.object(M.tk,'Toplevel') as top:
            M.history_path().with_name('masquer_demarrage.flag').touch()
            M.startup_center(None,True);top.assert_not_called()
    def test_start_actions(self):
        a=Mock(startup_window=None,login_in_progress=False,auto_login_pending=False)
        a.vision.key.return_value=a.fusion.profile='test'
        with patch.object(M,'tk') as tk,patch.object(M,'ttk'),patch.object(M,'history_path'):
            w=tk.Toplevel.return_value
            w.winfo_screenwidth.return_value=w.winfo_screenheight.return_value=900
            w.winfo_reqwidth.return_value=w.winfo_reqheight.return_value=600
            M.startup_center(a)
            calls=a.button.call_args_list
            self.assertEqual(len(calls),17)
            idx=next(i for i,c in enumerate(calls) if c.args[1]=='Site officiel ↗')
            with patch.object(M.webbrowser,'open') as browser:
                calls[idx].args[2]()
                browser.assert_called_once_with(M.ALECA_PAGE)
            a.auto_login_pending=True
            calls[idx+1].args[2]()
            a.fusion.install.assert_called_once_with(w)
            w.withdraw.assert_not_called()
            a.auto_login_pending=False
            calls[0].args[2]();a.fusion.toggle.assert_not_called();a.install_local_french.assert_not_called()
            calls[1].args[2]();a.fusion.toggle.assert_called_once();a.fusion.toggle_chat.assert_not_called()
            calls[2].args[2]();a.fusion.toggle_chat.assert_called_once()

    def test_unique_menu(self):
        a=M.App.__new__(M.App);a.root=Mock();a.sound=Mock(enabled=True)
        with patch.object(M.tk,'Menubutton'),patch.object(M.tk,'Menu'),patch.object(M.tk,'BooleanVar'):
            menu=M.v14_settings(a,Mock())
            labels=[c.kwargs['label'] for c in menu.add_command.call_args_list]
            self.assertEqual(len(set(labels)),9)
            self.assertEqual(menu.add_checkbutton.call_count,1)
            a.sound_var.get.return_value=False;a.toggle_sound();self.assertFalse(a.sound.enabled)
            a.sound_var.get.return_value=True;a.toggle_sound();a.sound.play.assert_called_once_with('select')
    def test_all_atlas_categories(self):
        h=M.AtlasHub.__new__(M.AtlasHub);h.right=Mock();h.app=Mock();h.label=Mock()
        h.index={'counts':{}};h.prefs=SimpleNamespace(recent=[]);seen=[];buttons=[]
        h.quick_category=seen.append
        def button(parent,text,fn,*args):
            if 'fiches' in text:buttons.append(fn)
            return Mock()
        h.button=button
        with patch.object(M.tk,'Frame'):h.home_view()
        for f in buttons:f()
        self.assertEqual(seen,['Warframes','Armes','Mods','Ressources','Reliques','Quêtes','Sources','Guides','Arcanes'])
    def test_tab_wrap(self):
        for width in range(300,1921):
            cols=M.v14_columns(width,90,9)
            self.assertTrue(1<=cols<=9 and cols*90<=width)
        self.assertEqual(M.v14_columns(720,90,9),5)
    def test_tabs_after_resize(self):
        strip=Mock();tabs=[Mock() for i in range(9)]
        for t in tabs:t.winfo_reqwidth.return_value=84
        h=SimpleNamespace(strip_tabs=tabs,metric=Mock());h.metric.winfo_reqwidth.return_value=100
        M.lumen_strip(h,strip);resize=strip.bind.call_args.args[1]
        for width,expected in [(1200,(9,True)),(720,(5,False)),(400,(3,False)),(1200,(9,True))]:
            resize(SimpleNamespace(width=width));self.assertEqual(h.tab_layout,expected)
            self.assertEqual(len({(t.grid.call_args.kwargs['row'],t.grid.call_args.kwargs['column']) for t in tabs}),9)
    def test_stock_context(self):
        for page in ['Acheter','Vendre']:
            a=SimpleNamespace(item={'slug':'abc'},page=page,show=Mock())
            M.App.open_stock12(a,page);a.show.assert_called_once_with('Stock')
            self.assertEqual(a.stock_context,(page,'abc'))
    def test_message_count(self):
        b=Mock();a=SimpleNamespace(nav={'Messages':b},wf_journal=SimpleNamespace(valid=lambda:True,contacts=[('a',M.WF_STATES[0]),('b',M.WF_STATES[2])]))
        M.wf_nav(a);b.configure.assert_called_once_with(text='  Messages (1)')

def main():
    global M,SANDBOX
    if not APP.is_file():raise SystemExit('Application introuvable : '+str(APP))
    with tempfile.TemporaryDirectory(prefix='wma-qa-',dir=HERE) as tmp:
        SANDBOX=tmp
        # Aucun stockage, compte ou fichier utilisateur réel ; sockets et programmes externes bloqués.
        with patch.dict(os.environ,{'HOME':tmp,'USERPROFILE':tmp,'APPDATA':tmp,'LOCALAPPDATA':tmp,'XDG_CACHE_HOME':tmp,'XDG_CONFIG_HOME':tmp}), \
             patch.object(socket.socket,'connect',blocked),patch.object(socket.socket,'connect_ex',blocked), \
             patch.object(socket.socket,'bind',blocked),patch.object(socket,'create_connection',blocked), \
             patch.object(socket,'getaddrinfo',blocked),patch.object(subprocess,'Popen',blocked), \
             patch('webbrowser.open',blocked),patch('urllib.request.urlopen',blocked):
            print('Source :', APP.name,flush=True)
            print('SHA256 :',hashlib.sha256(APP.read_bytes()).hexdigest(),flush=True)
            M=load_app()
            suite=unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
            result=unittest.TextTestRunner(verbosity=2).run(suite)
            print(f'BILAN : {result.testsRun} tests ; {len(result.failures)} échecs ; {len(result.errors)} erreurs ; {len(result.skipped)} ignorés',flush=True)
            return 0 if result.wasSuccessful() else 1

if __name__=='__main__':raise SystemExit(main())
