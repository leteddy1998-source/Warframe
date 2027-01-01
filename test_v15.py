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
    def test_v16_restore(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as td,patch.object(M,'history_path',return_value=Path(td)/'transactions.db'):
            a=Mock(page='Accueil',running=False,stock_page=None)
            v=a.vision=Mock(key=Mock(return_value='alice'),busy=False,revision167=0,path=Path(td)/'Lumen_Vision12.sqlite')
            f=a.fusion=M.Fusion122.__new__(M.Fusion122);f.v=v;f.a=a;f.generation=0;f.reload()
            with sqlite3.connect(v.path) as db:db.execute('CREATE TABLE stock12(owner TEXT PRIMARY KEY,stamp REAL,items TEXT)')
            db.close();f.accepted={'a':[3,120]};self.assertTrue(f.save());M.backup16('v16-a')
            f.accepted={'a':[1,121]};f.save();a.stock_page=Mock()
            with patch.object(M.filedialog,'askopenfilename',return_value=str(Path(td)/'Sauvegardes/v16-a-Lumen_Vision12.sqlite')),patch.object(M.messagebox,'askyesno',return_value=True):
                M.rollback16(a)
            self.assertEqual(M.savedhint16(f,'a'),3)
            self.assertEqual(f.seen['a'][0],0)
            self.assertIsNone(f.available('a'))
    def test_v16_badge_fallback(self):
        rows=[dict(text='Forma',x=50,y=250,boxes=[[50,250,90,20]])]
        with patch.object(M,'image165',side_effect=[({'a':5},'ok'),({'a':5},'ok'),({},'erreur')]):
            result=M.batch16(['x','y','z'],{},None,'owner',lambda:False)
        self.assertEqual(result[0],{'a':5})
        self.assertIn('1 non lue',result[1])
    def test_v16_relic(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as td:
            a=NS(atlas_preferences=NS(path=Path(td)/'local.db'),fusion=NS(profile='pc',seen={},accepted={'a':[1,100]}),vision=NS(alias={'alpha':'a','beta':'b'},key=lambda:'pc',counts={},cached={}))
            M.nx_store(a.atlas_preferences.path,'put','web:relic-LithA1',dict(rewards=dict(Intact=[dict(itemName='Alpha',chance=40),dict(itemName='Beta',chance=60)])))
            self.assertIn('60.0 %',M.warmrelic16(a,[('lith_a1_relic','Relique','')])[0][2])
    def test_v16_columns(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as td,patch.object(M,'history_path',return_value=Path(td)/'transactions.db'),patch.object(M.tk,'Menu') as menu,patch.object(M.tk,'BooleanVar'):
            p=Mock();p.t={'columns':('Objet','Libre','Prix moyen')}
            from unittest.mock import MagicMock
            p.t=MagicMock();p.t.__getitem__.return_value=('Objet','Libre','Prix moyen')
            M.stockmenu16(p)
            menu.return_value.add_checkbutton.call_args_list[0].kwargs['command']()
            p.t.configure.assert_called_with(displaycolumns=['Objet','Prix moyen'])
            M.stockmenu16(p)
            p.t.configure.assert_called_with(displaycolumns=['Objet','Prix moyen'])
    def test_v16_ideas(self):
        plan,total=M.plan16([('a',2,100),('b',10,75)],490)
        self.assertEqual((plan,total),([('a',2,100),('b',4,75)],500))
        self.assertEqual(M.plan16([],500),([],0))
    def test_v16_route(self):
        for text,kind in [('Que vendre pour obtenir 500 PL ?','Objectif'),('Combien vaut mon stock ?','Valeur'),('Quelles annonces sont trop chères ?','Annonces'),('Quelles reliques ouvrir ?','Reliques'),('Où trouver Nova ?','')]:
            self.assertEqual(M.route16(text),kind)
    def test_v16_cardvote(self):
        a=(50,15,'a');b=(180,15,'b');c=(51,15,'c')
        self.assertEqual(M.cardvote16([[a,b],[c,b],[a]])[0],['a','b'])
        self.assertEqual(M.cardvote16([[a,b],[c,b]])[0],['b'])
    def test_v16_overlap(self):
        result,images,n=M.merge16([({'a':2,'b':4,'d':1},{}),({'a':2,'b':5,'c':1,'d':7},{'implicit':{'c'}})])
        self.assertEqual(result,{'a':2,'b':0,'c':1,'d':0})
        self.assertEqual(n,3)
        self.assertEqual(M.merge16([({'x':1},{'implicit':{'x'}}),({'x':6},{})])[0],{'x':6})
    def test_v16_icon(self):
        from PIL import Image,ImageDraw
        img=Image.new('L',(620,380));draw=ImageDraw.Draw(img)
        for i in range(10):draw.line([(85+i*12,155),(180-i*5,238)],fill=220,width=5)
        sig=M.tiles16(img,[('a',100,270,100,20)])['a']
        self.assertEqual(M.match16(sig,{sig:'a'}),'a')
        self.assertIsNone(M.match16(sig,{sig:'a',format(int(sig,16)^1,'064x'):'b'}))
        b=io.BytesIO();img.save(b,format='PNG')
        self.assertEqual(M.badgepass16(b.getvalue(),[('a',100,270,100,20),('b',330,270,100,20)],lambda data:[dict(x=20,y=20,text='12',confidence=.98),dict(x=206,y=20,text='17',confidence=.5)]),{'a':12})
    def test_v16_backup(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as td,patch.object(M,'history_path',return_value=Path(td)/'transactions.db'):
            with sqlite3.connect(M.history_path()) as db:db.execute('create table ok(n)');db.execute('insert into ok values (123)')
            db.close();M.backup16('v16-test')
            with sqlite3.connect(Path(td)/'Sauvegardes/v16-test-transactions.db') as db:self.assertEqual(db.execute('select * from ok').fetchone(),(123,))
            db.close()
    def test_v16_revision(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as td:
            a=Mock(stock_page=None);v=Mock(path=Path(td)/'stock.db',busy=False,counts={},cached={},revision167=0,w=None)
            v.key.return_value='Alice'
            f=M.Fusion122.__new__(M.Fusion122);f.a=a;f.v=v;f.generation=0;f.reload()
            with sqlite3.connect(v.path) as db:db.execute('CREATE TABLE stock12(owner,stamp,items)')
            db.close()
            f.accepted={'a':[3,120]};f.save()
            M.remember16(f,['a','b'],'Lot')
            f.accepted={'a':[1,121],'b':[4,121]};f.save()
            self.assertIn('Lot',M.undo16(f))
            M.undo16(f,True);f.reload();self.assertEqual(f.accepted,{'a':[3,120]})
            M.remember16(f,['a'],'Test')
            with sqlite3.connect(v.path) as db:db.execute('insert into sold173 values(?,?)',('Alice','tx1'))
            db.close()
            with self.assertRaises(ValueError):M.undo16(f,True)
            v.key.return_value='Bob';f.reload()
            with self.assertRaises(ValueError):M.undo16(f,True)
    def test_v16_summary(self):
        import time
        with tempfile.TemporaryDirectory(dir=tmp.name) as td:
            a=NS(api=NS(sync_ok=True,token='demo'),byslug={k:dict(id=k,slug=k) for k in ('a','b','c')})
            a.byid=a.byslug
            v=a.vision=NS(path=Path(td)/'prices.db',key=lambda:'profile',orders=[dict(id='sale',itemId='a',type='sell',quantity=2,platinum=15)],match167=True,synced=time.time(),active=lambda:True,raw={},counts={},cached={},locked=set(),held={'a':2},a=a)
            f=a.fusion=NS(profile='profile',accepted={'a':(3,10),'b':(4,10),'c':(1,10)},seen={},available=lambda k:1 if k=='a' else 4)
            self.assertEqual(M.quotes16(a),{})
            for k in ['a','b']:M.savequote16(v,v.key(),k,dict(mean=10,count=5,bids=4,online=True))
            a.quoteOwner16=None
            d=M.summary16(a)
            self.assertEqual((d['total'],d['free'],d['valued'],d['missing']),(70,50,2,['c']))
            self.assertEqual(d['ideas'],[('b',4,10)])
            self.assertIn('Au-dessus',[x[1] for x in d['alerts']])
            v.match167=False;self.assertEqual(M.summary16(a)['ideas'],[])
            v.key=lambda:'different';self.assertFalse(M.quotes16(a))
    def test_v16_performance(self):
        self.assertEqual(M._idle_limit(NS(eco16=True,playing=True)),20)
        self.assertEqual(M._idle_limit(NS(eco16=True,playing=False)),60)
    def test_v16_start(self):
        with tempfile.TemporaryDirectory(dir=tmp.name) as td,patch.object(M,'tk') as tk:
            a=Mock(page='Accueil',api=NS(token=''),mine=[],eco16=False,running=False)
            a.vision=Mock(path=Path(td)/'test.db',orders=None,counts={},raw={},cached={},busy=False)
            a.vision.key.return_value='x'
            a.fusion=NS(profile='x',seen={},accepted={});a.tree.return_value.yview.return_value=();a.tree.return_value.get_children.return_value=()
            tk.StringVar.return_value.get.return_value=''
            home=M.Home16(a)
            self.assertEqual(len(home.cards),6)
            a.tree.assert_called_once()
            self.assertIn('Accueil',[e[0] for _,section in M.V14_SECTIONS for e in section])
            nav=M.LumenNavigation(NS(page='Stock',show=Mock()))
            nav.home();nav.app.show.assert_called_with('Accueil')
    def test_v16_profilecache(self):
        import time
        with tempfile.TemporaryDirectory(dir=tmp.name) as td:
            a=NS(vision=NS(key=lambda:'x',path=Path(td)/'prices.db'))
            M.quotes16(a);M.savequote16(a.vision,'x','item',dict(mean=5))
            a.quoteOwner16=None
            with patch.object(M.time,'time',return_value=time.time()+370):self.assertFalse(M.quotes16(a))
    def test_potential173(self):
        def sale(key,qty,p,**kw):
            return dict(dict(id=key,type='sell',visible=True,quantity=qty,platinum=p),**kw)
        a=sale('a',3,10)
        rows=[a,a,sale('bulk',6,10,perTrade=3),sale('hidden',2,5,visible=False),
              sale('buy',10,500,type='buy'),sale('gone',2,20,closed=True)]
        contracts=[dict(id='r',direct=True,visible=True,buyout_price=40),dict(id='bid',direct=False,starting_price=300)]
        self.assertEqual(M.potential173(rows,contracts),(90,10,False))
        self.assertEqual(M.potential173(rows+[sale('bad',5,4,perTrade=3)],contracts),(90,10,True))
        self.assertEqual(M.pl173(100),'100 PL')
        self.assertEqual(M.potential173([],[]),(0,0,False))
    def test_sold173(self):
        import time
        with tempfile.TemporaryDirectory() as td,patch.object(M,'history_path',return_value=Path(td)/'history.db'):
            a=Mock(page='Suivi des ventes',api=Mock(token='fake',user_id='alice',sync_ok=True,sync_report='OK'))
            a.browse_platform.return_value='pc'
            a.byid={k:dict(id=k,slug=k) for k in ('forma','lex','part','kit_set')}
            a.byslug=a.byid
            v=a.vision=object.__new__(M.Vision12)
            v.a=a;v.w=None;v.version=0;v.stop_scan=Mock();v.reset()
            f=a.fusion=object.__new__(M.Fusion122)
            f.a=a;f.v=v;f.generation=0;f.reload()
            stamp=int(time.time()-86400)
            v.raw={'import':1};v.counts={'lex':4,'part':3};v.stocktime=stamp;v.remember_stock()
            f.accepted={'forma':[5,stamp]};self.assertTrue(f.save())
            key=v.key()
            o=dict(id='sale',itemId='forma',type='sell',quantity=3,platinum=10)
            a.selected_listing.return_value=('order',o);a.listing_account.return_value=('alice','Alice')
            a.api.close_checked.return_value=dict(id='tx1',quantity=2)
            a.job.side_effect=lambda text,work,done:done(work())
            with patch.object(M.simpledialog,'askinteger',side_effect=[2,20]),patch.object(M.messagebox,'askyesno',return_value=True):
                M.App.close_order(a)
            self.assertEqual(f.accepted['forma'][0],3)
            M.sold173(a,key,'tx1',{'forma':1},2)
            self.assertEqual(f.accepted['forma'][0],3)
            parts=M.sold_parts173(a.byid['kit_set'],o,{'kit_set':{'lex':1,'part':2}})
            M.sold173(a,key,'tx2',parts,1)
            v.reset();f.reload()
            self.assertEqual(v.cached,{'lex':3,'part':1})
            self.assertEqual(f.accepted['forma'][0],3)
            M.sold173(a,key,'tx2',parts,1)
            self.assertEqual(v.cached['part'],1)
            M.sold173(a,key,'tx3',{'forma':1},3)
            f.reload();self.assertNotIn('forma',f.accepted)
            self.assertEqual(M.sold_parts173(a.byid['lex'],dict(type='buy'),{}),{})
            self.assertEqual(M.sold_parts173(a.byid['lex'],dict(type='sell',rank=2),{}),{})
    def test_restart173(self):
        import time
        with tempfile.TemporaryDirectory() as td,patch.object(M,'history_path',return_value=Path(td)/'history.db'):
            a=Mock(page='Stock',api=NS(token='fake',user_id='alice',sync_ok=True))
            a.browse_platform.return_value='pc'
            a.byid={k:dict(id=k,slug=k) for k in ('forma','lex','part','kit_set')}
            a.byslug=a.byid
            def reopen():
                v=a.vision=object.__new__(M.Vision12)
                v.a=a;v.w=None;v.version=0;v.stop_scan=Mock()
                v.reset()
                f=a.fusion=object.__new__(M.Fusion122)
                f.a=a;f.v=v;f.generation=0;f.reload()
                return v,f
            v,f=reopen()
            then=int(time.time()-86400)
            v.counts={'lex':4,'part':3};v.stocktime=then;v.remember_stock()
            f.accepted={'forma':[5,then]};self.assertTrue(f.save())
            v,f=reopen()
            self.assertIsNone(f.available('forma'))
            self.assertIsNone(f.available('lex'))
            v.orders=[];v.synced=time.time();v.match167=True;v.recalc()
            self.assertEqual(M.eligible172(a,v),{'lex':4,'part':3,'forma':5})
            self.assertEqual(M.display167(v,f,'lex',True),'4 · ancien')
            for k,n in [('lex',4),('forma',5)]:
                v.draft=(v.key(),k,n,v.raw,v.synced)
                self.assertTrue(v.protect_draft(M.order_payload(a.byid[k],8,n)))
                self.assertFalse(v.protect_draft(M.order_payload(a.byid[k],8,n+1)))
            v.orders=[dict(id='sale',itemId='lex',type='sell',quantity=2,visible=False),
                      dict(id='set',itemId='kit_set',type='sell',quantity=1)]
            v.sets={'kit_set':{'part':2}};v.recalc()
            self.assertEqual(f.available('lex'),2)
            self.assertEqual(f.available('part'),1)
            self.assertEqual(M.eligible172(a,v),{'forma':5})
            f.seen['forma']=[0,then]
            self.assertIsNone(f.available('forma'))
            v.locked.add('lex');self.assertEqual(f.available('lex'),0)
            v.synced-=121;self.assertIsNone(f.available('part'))
            a.api.user_id='bob'
            v,f=reopen()
            self.assertFalse(v.cached or f.accepted)
    def test_confirm172(self):
        import time
        a=Mock(page='Stock',running=False,byslug={k:dict(id=k,slug=k) for k in ('a','b')})
        v=Mock(busy=False,counts={},orders=[],synced=time.time(),held={},locked=set(),a=a)
        v.key.return_value='pc'
        f=NS(profile='pc',accepted={k:(2,time.time()) for k in a.byslug},seen={},available=lambda k:2)
        a.fusion=f
        g=M.Group172.__new__(M.Group172)
        g.p=Mock(a=a,v=v,owner='pc')
        a.stock_page=g.p
        g.items={'a':2,'b':2};g.prices={'a':11,'b':90};g.qty={'a':1,'b':2}
        g.off={'b'};g.box=Mock();g.frozen=False;g.tree=Mock();g.note=Mock()
        g.tree.get_children.return_value=['a','b']
        with patch.object(M.messagebox,'askyesno',side_effect=[False,True]) as confirm,patch.object(M,'publish172') as send:
            g.send();a.job.assert_not_called()
            self.assertNotIn('90 p',confirm.call_args.args[1])
            g.send();a.job.assert_called_once()
            a.job.call_args.args[1]()
            self.assertEqual(send.call_args.args[2],[('a',M.order_payload(a.byslug['a'],11,1))])
            a.api.create_verified.assert_not_called()
    def test_poll172(self):
        import queue,threading
        m=dict(id='a',slug='a')
        p=Mock(rows={'a':m},market172={},pending172=None,batch172=None,inbox172=queue.Queue())
        p.a.running=p.v.busy=False;p.a.byslug={'a':m};p.a.api.user_id='tester'
        p.t.selection.return_value=['a'];p.t.get_children.return_value=['a']
        data=[dict(id='sale',itemId='a',type='sell',platinum=9,user=dict(id='one',status='online'))]
        with patch.object(M,'public15',return_value=data) as fetch:
            M.Stock12.poll172(p)
            result=p.inbox172.get(timeout=3);p.inbox172.put(result)
            M.Stock12.poll172(p)
            p.t.set.assert_called_once_with('a','Prix moyen','9 p')
            fetch.assert_called_once()
    def test_mean172(self):
        item=dict(id='a',slug='a',maxRank=5)
        def row(i,p,**kw):
            return dict(dict(id=i,itemId='a',type='sell',rank=0,platinum=p,user=dict(id=i,status='ingame')),**kw)
        data=[row('one',5),row('two',10),row('two',10),row('me',80),row('rank',75,rank=2),row('off',50,visible=False),row('buy',55,type='buy'),row('other',45,itemId='b')]
        stats=M.mean172(data,item,'me')
        self.assertEqual(M.mean_text172((1,stats)),'7,5 p')
        self.assertEqual(stats['count'],2)
        self.assertIsNone(M.mean172(data[3:],item,'me'))
    def test_eligible172(self):
        import time
        keys=['ok','hidden','locked','uncertain','part','old']+[str(i) for i in range(45)]
        f=NS(accepted=dict.fromkeys(keys),seen={'uncertain':1},profile='pc',available=lambda k:None if k=='old' else 2)
        a=Mock(fusion=f,byslug={k:dict(slug=k,id=k) for k in keys})
        v=Mock(a=a,counts={},orders=[dict(id='sale',type='sell',itemId='hidden',visible=False)],synced=time.time(),locked={'locked'},held={'part':2})
        v.key.return_value='pc'
        eligible=M.eligible172(a,v)
        self.assertEqual(set(eligible),set(keys[6:])|{'ok'})
        a.api.sync_ok=False
        self.assertFalse(M.eligible172(a,v))
    def test_publish172(self):
        plans=[(k,M.order_payload(dict(id=k),10,2)) for k in ['a','b']]
        for mode,expected in [('ok',2),('change',1),('expired',0),('unknown',1)]:
            api=M.Client();api.user_id='tester';rows=[]
            def sync():
                api.sync_ok=True;api.sync_rows=list(rows)
                if mode=='change' and api.write.call_count==1 and api.sync_orders.call_count==3:
                    api.sync_rows.append(dict(id='other',itemId='b',type='sell',quantity=3))
                return api.sync_rows
            def write(path,method,payload):
                rows.append(dict(payload,id='id'+payload['itemId']))
                return {} if mode=='unknown' else rows[-1]
            api.write=Mock(side_effect=write);api.sync_orders=Mock(side_effect=sync)
            done,failed=M.publish172(api,[],plans,lambda q:mode!='expired')
            self.assertEqual(api.write.call_count,expected)
            self.assertEqual(len(done),0 if mode=='unknown' else expected)
            self.assertEqual(failed is None,mode=='ok')
    def test_group172(self):
        g=M.Group172.__new__(M.Group172)
        g.items={'a':1,'b':2,'c':3};g.frozen=False;g.prices={'a':5,'b':8};g.off=set()
        g.tree=Mock();g.tree.get_children.return_value=list(g.items)
        g.fill=Mock();g.summary=Mock()
        g.toggle('b');self.assertEqual(g.selected(),['a'])
        g.toggle_all();self.assertEqual(g.selected(),[])
        g.toggle_all();self.assertEqual(g.selected(),['a','b'])
    def test_lex171(self):
        rows=[dict(text='—_ O2',boxes=[[92,108,51,4],[282,84,52,30]]),
              dict(text='Lex Prime - Lex Prime',boxes=[[40,253,39,22],[89,252,67,23],[166,264,6,2],[331,252,39,23],[380,253,67,21]]),
              dict(text='Culasse (Schema)',boxes=[[62,280,90,23],[334,280,109,28]])]
        lookup={'lexprimeculasse':'receiver','lexprimeschema':'blueprint','lexprime':'base'}
        for symbol in ['O2','✓2','2']:
            rows[0]['text']='—_ '+symbol
            self.assertEqual(M.inventory165(rows,lookup,True)[0],{'blueprint':2,'receiver':1})
        self.assertIn('Matrix00=-4',M.gold171())
        self.assertEqual(M.merge170([{"a":0,"b":0},{"a":2}],{"a","b"})[0],{"a":2,"b":1})
    def test_old171(self):
        import time
        f=NS(profile='pc',seen={},accepted={'a':(2,time.time()-1000)})
        v=Mock(counts={},raw={},cached={'b':4})
        v.key.return_value='pc'
        self.assertEqual(M.display167(v,f,'a',True),'2 · ancien')
        self.assertEqual(M.display167(v,f,'b',True),'4 · ancien')
        self.assertEqual(M.display167(v,f,'a',False),'—')
        self.assertIsNone(M.origin_qty(v,f,'a'))
    def test_stack170(self):
        lookup={'forma':'f','forma2':'alt'}
        for text,n in [('x12 Forma',12),('Forma×3',3),('Forma x 1 234',1234),('Forma x 4',4)]:
            self.assertEqual(M.inventory165([dict(text=text)],lookup,True)[0],{'f':n})
        self.assertEqual(M.inventory165([dict(text='Forma 2')],lookup,True)[0],{'alt':0})
        self.assertEqual(M.merge170([{'a':0,'b':5,'c':10},{'a':3,'b':5,'c':18}])[0],{'a':3,'b':5,'c':0})
    def test_cards170(self):
        rows=[dict(text=t,boxes=[[x,y,w,18]]) for t,x,y,w in [('Atlas Pr1me',20,30,160),('Châssis',66,55,68),('Paris Prime',260,30,120),('Grip',300,55,40)]]
        a=M.cards170(rows,{'atlasprimechassis':'a','parisprimegrip':'b'})
        self.assertEqual(M.compare_cards170([a,[(319,18,'b')]])[0],['a','b'])
        self.assertEqual(M.compare_cards170([a,[(320,18,'c')]])[0],['a'])
        self.assertIn('SetColorMatrix',M.win168(True))
    def test_disagree170(self):
        import json,base64
        def reply(t):return NS(returncode=0,stdout=base64.b64encode(json.dumps([dict(text=t)]).encode()))
        with patch.object(M,'flag15',return_value=Path('missing170')),patch.dict(os.environ,{'SystemRoot':'mock'}),patch.object(M.subprocess,'run',side_effect=[reply('Forma x 7'),reply('Forma x 1'),reply('Forma x 7'),reply('Forma'),reply('Forma x 9')]):
            self.assertEqual(M.image165(__file__,{'forma':'f'})[0],{'f':0})
            self.assertEqual(M.image165(__file__,{'forma':'f'})[0],{'f':9})
    def test_union169(self):
        import time
        def order(k,**kw):
            return dict(dict(itemId=k,id=k,type='sell',quantity=2),**kw)
        hidden=order('hidden',visible=False)
        v=Mock(orders=[hidden,hidden,order('both'),order('closed',closed=True),order('buy',type='buy')],
               held={'both':2,'hidden':2},raw={},cached={},cached_at=0,counts={},locked=set(),deltas={})
        v.key.return_value='pc'
        v.quote.return_value=(None,None,0,0,0)
        f=NS(profile='pc',accepted={'both':(3,time.time()),'free':(1,time.time())},seen={},available=lambda k:1,read164='')
        a=Mock(fusion=f,catalog=[dict(slug=k,id=k) for k in ('hidden','both','buy','free','closed')])
        p=Mock(a=a,v=v,page=0,mode=None,delay=None)
        p.t.get_children.return_value=()
        p.t.selection.return_value=()
        p.q.get.return_value=''
        def rows(scope,known=True):
            p.scope.get.return_value=scope
            p.verified.return_value=known
            p.t.insert.reset_mock()
            M.Stock12.refresh(p)
            return {c.kwargs['iid']:c.kwargs['values'][1:5] for c in p.t.insert.call_args_list}
        r=rows('Stock')
        self.assertEqual(list(r),['free','hidden','both'])
        self.assertEqual(r['hidden'],['—','En vente · masquée','—','2 *'])
        self.assertEqual(r['both'],[3,'En vente',1,'2'])
        self.assertEqual(list(rows('En vente')),['hidden','both'])
        self.assertEqual(list(rows('Pas en vente')),['free'])
        self.assertFalse(rows('Pas en vente',False))
    def test_last168(self):
        for owned,held,locked,expected in [(1,0,False,1),(3,2,False,1),(3,3,False,0),(1,0,True,0)]:
            self.assertEqual(M.balance165(owned,held,locked),expected)
    def test_click168(self):
        page=Mock(rows={'x':dict(id='abc',slug='x')})
        page.v.orders=[];page.a.running=False;page.a.startup_preparing=False
        page.t.identify_region.return_value='cell';page.t.identify_row.return_value='x'
        page.t.selection.return_value=['x'];page.a.fusion.available.return_value=1
        page.a.fusion.accepted={'x':[1,1]};page.a.fusion.seen={};page.v.counts={}
        page.prepare=lambda title:M.Stock12.prepare(page,title)
        event=NS(x=10,y=15)
        M.Stock12.sell168(page,event)
        page.v.sell_from_stock.assert_called_once_with('x')
        order=dict(type='sell',itemId='abc',id='old',quantity=1)
        page.v.orders=[order]
        M.Stock12.sell168(page)
        page.edit.assert_called_once_with(order)
        page.v.orders=[];page.a.fusion.available.return_value=0
        M.Stock12.sell168(page,event)
        page.t.identify_region.return_value='heading'
        M.Stock12.sell168(page,event)
        page.v.sell_from_stock.assert_called_once()
        page.a.api.create_verified.assert_not_called()
    def test_cpu_recovery168(self):
        import base64
        png=NS(returncode=0,stdout=b'\x89PNGimage')
        fail=NS(returncode=35,stdout=b'')
        with patch.object(M,'flag15') as flag,patch.object(M,'_reader15') as reader,patch.dict(os.environ,{'SystemRoot':'mock'}),patch.object(M.time,'sleep'),patch.object(M.subprocess,'run',side_effect=[png,fail,fail]) as proc:
            flag.return_value.exists.return_value=True
            reader.read.return_value=[]
            reader.infer.return_value=[dict(text='Forma x 3')]
            self.assertEqual(M.image165(None,{'forma':'x'})[0],{'x':3})
            reader.infer.assert_called_once_with(png.stdout,False)
            script=base64.b64decode(proc.call_args.args[0][-1]).decode('utf-16le')
            self.assertIn('CreateCopyFromBuffer',script)
            self.assertNotIn('BitmapDecoder]::CreateAsync',script)
            self.assertIn('reconnaissance',M.reason168(35))
    def test_tab_routes167(self):
        v=Mock();v.a.page='Outils'
        for old,index in [(0,0),(3,1),(4,2),(5,3)]:
            M.Vision12.open(v,old)
            v.tabs.select.assert_called_with(index)
        M.Vision12.open(v,1);v.a.show.assert_called_with('Stock')
        M.Vision12.open(v,2);v.a.show.assert_called_with('Origin')
    def test_stale_market167(self):
        a=Mock(running=False,byid={})
        v=a.vision;v.key.return_value='pc';v.busy=False;v.revision167=1
        page=Mock(a=a,v=v,owner='pc')
        M.Stock12.sync(page,True)
        done=a.job.call_args.args[2]
        v.revision167=2
        done(([],{}))
        self.assertIsNone(v.orders);self.assertEqual(page.next_sync,0)
    def test_compare167(self):
        import time
        a=NS(api=NS(token='mock',sync_ok=True),byid={'item':{'slug':'forma'}},byslug={'forma':{}})
        v=NS(a=a,orders=[],active=lambda:True,key=lambda:'pc',counts={},cached={},locked=set(),sets={},w=None,synced=time.time(),match167=False)
        f=a.fusion=object.__new__(M.Fusion122)
        f.v=v;f.profile='pc';f.seen={'forma':[5,int(time.time())]};f.accepted={};f.save=Mock(return_value=True)
        order=dict(type='sell',id='sale',quantity=2,itemId='item',visible=False)
        v.orders=[order,dict(order)]
        M.Vision12.recalc(v)
        self.assertIsNone(f.available('forma'))
        self.assertEqual(M.display167(v,f,'forma',M.compared167(v)),'—')
        v.match167=True
        M.Vision12.recalc(v)
        self.assertEqual(M.display167(v,f,'forma',M.compared167(v)),5)
        self.assertEqual(f.available('forma'),3)
        v.keep=True;self.assertEqual(f.available('forma'),3)
        v.locked.add('forma');self.assertEqual(f.available('forma'),0)
        v.locked.clear()
        a.api.sync_ok=False;self.assertIsNone(f.available('forma'))
        a.api.sync_ok=True;v.synced-=121;self.assertIsNone(f.available('forma'))
        v.synced=time.time()
        f.seen={'forma':[1,int(time.time())]};M.Vision12.recalc(v)
        self.assertIsNone(f.available('forma'))
        self.assertEqual(M.display167(v,f,'forma',True),'À vérifier')
        f.seen={'forma':[0,int(time.time())]};M.Vision12.recalc(v)
        self.assertEqual(M.display167(v,f,'forma',True),'À saisir')
        self.assertIsNone(f.available('forma'))
    def test_third167(self):
        import base64,json
        png=NS(returncode=0,stdout=b'\x89PNGimage')
        ok=NS(returncode=0,stdout=base64.b64encode(json.dumps([dict(text='Forma x 7')]).encode()))
        fail=NS(returncode=1,stdout=b'')
        with patch.object(M,'flag15',return_value=Path('missing167')),patch.dict(os.environ,{'SystemRoot':'mock'}),patch.object(M.time,'sleep'),patch.object(M.subprocess,'run',side_effect=[png,ok,ok,png,ok,ok,png,fail,ok,png,fail,fail,png,ok,ok]) as proc:
            for i in range(3):self.assertEqual(M.image165(None,{'forma':'f'})[0],{'f':7})
            self.assertEqual(proc.call_args_list[7].kwargs['input'],proc.call_args_list[8].kwargs['input'])
            self.assertNotEqual(proc.call_args_list[7].args[0][-1],proc.call_args_list[8].args[0][-1])
            self.assertFalse(M.image165(None,{'forma':'f'})[0])
            self.assertEqual(M.image165(None,{'forma':'f'})[0],{'f':7})
    def test_paste166(self):
        a=Mock(page='Stock');a.root.grab_current.return_value=None
        with patch.object(M,'lumen_image_clip',return_value=True):
            self.assertEqual(M.paste166(a),'break')
            a.vision.stock_image165.assert_called_once_with(True)
            a.page='Outils';a.vision.tabs.index.return_value=0
            self.assertEqual(M.paste166(a),'break')
            a.vision.reward_image165.assert_called_once_with(True)
            a.vision.tabs.index.return_value=3
            self.assertIsNone(M.paste166(a))
        with patch.object(M,'lumen_image_clip',return_value=False):
            a.page='Stock';self.assertIsNone(M.paste166(a))
    def test_migration166(self):
        import json,time
        a=Mock()
        with tempfile.TemporaryDirectory(dir=tmp.name) as td:
            a.vision.path=Path(td)/'sync.db';a.vision.key.return_value='local'
            f=M.Fusion122(a)
            old=dict(seen={'a':[4,int(time.time())]},accepted={'b':[3,int(time.time())]},stats=True,relics=[])
            with sqlite3.connect(a.vision.path) as db:
                db.execute('INSERT INTO fusion122 VALUES(?,?,?)',('local',json.dumps(old),b'fake'))
            f.reload()
            self.assertEqual(f.seen,old['seen']);self.assertEqual(f.accepted,old['accepted'])
            with sqlite3.connect(a.vision.path) as db:
                state,secret=db.execute('SELECT preferences,secret FROM fusion122').fetchone()
                self.assertIsNone(secret);self.assertEqual(set(json.loads(state)),{'seen','accepted'})
            self.assertFalse(hasattr(f,'fetch'))
    def test_paste_stock166(self):
        v=Mock(alias={'forma':'forma'},busy=False,revision167=0)
        v.a.fusion.profile=v.key.return_value='pc'
        v.task=lambda work,done:done(work(lambda:False))
        with patch.object(M,'image165',return_value=({'forma':4},'ok')):
            M.Vision12.stock_image165(v,True)
        v.a.fusion.ingest165.assert_called_once_with({'forma':4},True)
        v.a.stock_page.scope.set.assert_called_once_with('Stock')
        v.a.stock_page.sync.assert_called_once_with(True)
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
        v.recalc=lambda:setattr(v,'held',M.v12_available({},a.byid,v.orders or [],set(),{})[0])
        page=Mock(a=a,v=v,owner='pc')
        M.Stock12.sync(page,True)
        self.assertEqual(a.mine,[order])
        self.assertEqual(v.held,{'forma':2})
        self.assertEqual(M.state165(True,5,v.held['forma'],True,False),('En vente',3))
    def test_orders165(self):
        items={'1':dict(slug='a'),'2':dict(slug='kit_set')}
        order=dict(type='sell',itemId='1',id='sale',quantity=2,visible=False)
        orders=[order,dict(order),dict(order,id='buy',type='buy'),dict(order,id='past',closed=True)]
        held,free,w=M.v12_available({'a':5},items,orders,set(),{})
        self.assertEqual((held,free,w),({'a':2},{'a':3},[]))
        self.assertEqual(len(M.market_index12(orders)['1','sell']),1)
        self.assertEqual(M.state165(True,5,2,True,False),('En vente',3))
        self.assertEqual(M.state165(True,5,0,False,False),('Pas en vente',5))
        self.assertEqual(M.state165(False,5,0,False,False),('À vérifier',None))
        orders.append(dict(order,id='set',itemId='2',quantity=1))
        self.assertEqual(M.v12_available({'a':5},items,orders,set(),{'kit_set':{'a':2}})[1],{'a':1})
        with self.assertRaises(ValueError):M.v12_available({'a':5},items,[order,dict(order,quantity=3)],set(),{})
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
        with patch.object(M,'flag15',return_value=Path('missing165')),patch.dict(os.environ,{'SystemRoot':'mock'}),patch.object(M.subprocess,'run',side_effect=[NS(returncode=0,stdout=png),reply,reply,NS(returncode=11,stdout=b'')]) as proc:
            self.assertEqual(M.image165(None,{'forma':'f'})[0],{'f':7})
            self.assertEqual(proc.call_args.kwargs['input'],png)
            self.assertFalse(M.image165(None,{'forma':'f'})[0])
    def test_grid165(self):
        rows=[dict(text='12 24',boxes=[[45,50,20,20],[340,50,20,20]]),dict(text='Atlas Prime Forma',boxes=[[40,160,50,20],[100,160,55,20],[340,160,50,20]])]
        lookup={'atlasprime':'a','forma':'f'}
        self.assertEqual(M.inventory165(rows,lookup)[0],{'a':12,'f':24})
        self.assertEqual(M.inventory165(rows[1:],lookup)[0],{})
        self.assertEqual(M.inventory165(rows[1:],lookup,True)[0],{'a':1,'f':1})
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
            self.assertEqual(f.seen['forma'][0],0)
            self.assertIsNone(f.available('forma'))
            f.v.key.return_value='other';f.reload()
            self.assertFalse(f.seen)
    def test_image165(self):
        import json,base64
        reply=NS(returncode=0,stdout=base64.b64encode(json.dumps([dict(text='Forma x 7')]).encode()))
        with patch.object(M,'flag15',return_value=Path('missing165')),patch.dict(os.environ,{'SystemRoot':'mock'}),patch.object(M.subprocess,'run',return_value=reply) as proc:
            self.assertEqual(M.image165(__file__,{'forma':'f'})[0],{'f':7})
            self.assertEqual(proc.call_args.kwargs['env']['LUMEN_CAPTURE'],'')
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
        with patch.object(M,'tk') as tk,patch.object(M,'ttk'),patch.object(M,'installed15',return_value=False),patch.object(M,'web154',return_value=False):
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
        old=b'"""Warframe Market Assistant 16.0.0 test"""\nx=1\n'
        new=old.replace(b'16.0.0',b'16.0.1')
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
        old=b'"""Warframe Market Assistant 16.0.0 test"""\nx=1\n'
        new=old.replace(b'16.0.0',b'16.0.1')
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
    def test_hide_detected(self):
        data={'fr':(0,0),'web':(0,0),'ocr':(0,0)}
        with patch.object(M,'tk') as tk,patch.object(M,'models153',return_value=data),patch.object(M.shutil,'disk_usage',return_value=NS(free=1000000000)),patch.object(M.threading,'Thread'):
            attach,sync,preview=M.space153(NS(qengine=None),Mock())
            bars={k:Mock() for k in data}
            for k,bar in bars.items():attach(k,bar)
            sync()
            for k in ('fr','web'):
                bars[k].pack_forget.assert_called_once();self.assertFalse(preview(k))
            for k in ('ocr',):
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
        old=b'"""Warframe Market Assistant 16.0.0 test"""\nx=1\n'
        new=old.replace(b'16.0.0',b'16.0.1')
        packet=make(old,new,key)
        self.assertEqual(M.verify15(packet,pub,old),(new,'16.0.1'))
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
