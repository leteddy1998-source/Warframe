"""Non-régression V17. Profils temporaires et faux Market sans connexion."""
import tempfile,unittest,os,json,base64,time,io
from pathlib import Path
from unittest.mock import patch,Mock
from types import SimpleNamespace as NS
import test_hors_ligne as qa
tmp=tempfile.TemporaryDirectory(dir=qa.HERE)
os.environ['LOCALAPPDATA']=tmp.name
M=qa.load_app()

def order(i):
    return dict(id=i,itemId=i,type='sell',platinum=8,quantity=3,perTrade=1,visible=True,createdAt='2026-01-03T11:00:00Z')

def sale(i):
    return (order(i),i,1,8,{i:1})

class Evolution(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=tmp.name)
        self.addCleanup(self.tmp.cleanup)
        folder=Path(self.tmp.name)
        self.guard=patch.object(M,'history_path',return_value=folder/'db.sqlite')
        self.guard.start();self.addCleanup(self.guard.stop)
        a=self.a=M.App.__new__(M.App)
        a.root=Mock();a.content=Mock();a.running=False;a.page='Messages';a.browse_platform=lambda:'pc'
        a.api=NS(token='fictif',user_id='123',user='test',sync_ok=True,sync_rows=[order('a'),order('b')])
        a.mine=list(a.api.sync_rows)
        a.status=Mock();a.history=M.History(folder/'db.sqlite');self.addCleanup(a.history.db.close)
        a.vision=M.Vision12(a);a.origin=Mock();a.fusion=M.Fusion122(a)
        a.byslug=a.byid={s:{'id':s,'slug':s} for s in 'ab'}
        v=a.vision;v.orders=list(a.mine);v.synced=time.time();v.match167=True;v.locked=set()
        a.fusion.accepted={s:[5,int(time.time())] for s in 'ab'}
        a.fusion.save();v.recalc()
        def fake(o,q):
            a.api.close_verified17=True
            a.api.sync_rows=[dict(row,quantity=row['quantity']-q) if row['id']==o['id'] else row for row in a.api.sync_rows]
            return dict(id='tx-'+o['id'],originId=o['id'],createdAt='2026-01-03T13:00:00Z')
        a.api.close_checked=Mock(side_effect=fake)
        a.job=lambda msg,task,done:done(task())
    def test_scoped(self):
        a=self.a;self.assertTrue(M.log17(a,'reply','fr','Test'))
        self.assertEqual(M.rows17(a,'reply')[0][2],'Test')
        a.api.user_id='x';self.assertFalse(M.rows17(a,'reply'))
        a.vision.reset();self.assertFalse(M.rows17(a,'reply'))
    def test_two_sales_one_trade(self):
        a=self.a
        M.commit17(a,'test',[sale('a'),sale('b')])
        self.assertEqual(len(a.history.profit_rows('test')),2)
        self.assertEqual(len(M.rows17(a,'sold')),2)
        self.assertEqual(M.rows17(a,'sold')[0][2]['delay'],7200)
        self.assertEqual([x[0] for x in a.fusion.accepted.values()],[4,4])
        a.fusion.reload();self.assertEqual(a.fusion.accepted['b'][0],4)
        a.history.init_trades()
        self.assertEqual(a.history.db.execute('select count(*) from atlas_trades').fetchone()[0],1)
    def test_no_retry(self):
        a=self.a;a.api.close_checked.side_effect=TimeoutError()
        M.commit17(a,'test',[sale('a'),sale('b')])
        self.assertEqual(a.api.close_checked.call_count,1)
        self.assertEqual(a.history.profit_rows('test'),[])
        self.assertEqual(a.fusion.accepted['a'][0],5)
    def test_partial(self):
        a=self.a;fake=a.api.close_checked.side_effect
        def second(o,q):
            if o['id']=='b':raise TimeoutError()
            return fake(o,q)
        a.api.close_checked.side_effect=second
        M.commit17(a,'test',[sale('a'),sale('b')])
        self.assertEqual(len(a.history.profit_rows('test')),1)
        self.assertEqual([n for n,_ in a.fusion.accepted.values()],[4,5])
    def test_account_changed(self):
        self.a.api.user_id='other'
        M.commit17(self.a,'test',[sale('a')]);self.a.api.close_checked.assert_not_called()
    def test_bad_reply(self):
        a=self.a;a.api.close_checked.side_effect=lambda *x:dict(id='tx',originId='other')
        M.commit17(a,'test',[sale('a')])
        self.assertEqual(a.history.profit_rows('test'),[])
    def test_lot(self):
        lot=dict(order('a'),quantity=6,perTrade=3)
        self.assertEqual(M.check17([(lot,'a',6,16,{'a':1})],{'a':6}),16)
        with self.assertRaises(ValueError):M.check17([(lot,'a',2,16,{'a':1})],{'a':6})
    def test_shared_parts(self):
        with self.assertRaises(ValueError):M.check17([sale('a'),(order('b'),'b',1,5,{'a':2})],{'a':2})
    def test_duplicate(self):
        with self.assertRaises(ValueError):M.check17([sale('a')]*2,{'a':10})
    def test_empty(self):
        with self.assertRaises(ValueError):M.check17([],{})
    def test_unverified(self):
        with self.assertRaises(ValueError):M.check17([sale('a')],{'a':None})
    def test_limits(self):
        for q in (True,0,-1,4,1.1):
            with self.assertRaises(ValueError):M.check17([(order('a'),'a',q,9,{'a':1})],{'a':10})
    def test_aliases(self):
        self.assertEqual(M.requests17(['WTB Nova Prime for 10p','WTB Nova Prime for 11p','WTS Nova Prime for 20p'],{'novaprime':'nova'}),{('nova',None):10})
    def test_totals(self):
        day=M.datetime(2026,1,31).date()
        with patch.object(M,'local_day',side_effect=lambda d:d):
            res,items,days=M.totals17([('A',1,8,(day-M.timedelta(days=n)).isoformat(),'Market') for n in [0,1,6,7,14,29,30,-1]],day)
        self.assertEqual((res[1,False],res[7,False],res[7,True],res[30,False],items['A']),(8,24,8,48,6))
    def test_kinds(self):
        for lines,kind in [(['Inventaire','Lith A1'],'Stock'),(['Choisissez une récompense'],'Fissure'),(['Axi B12'],'Relique'),(['+70% feu','-10 % vitesse'],'Riven'),(['Nova Prime'],'')]:
            self.assertEqual(M.classify17(lines),kind)
    def test_singles(self):
        lines=[dict(text='Forma',x=120,y=300,boxes=[[120,300,75,25]])]
        implicit=set();found,_=M.inventory165(lines,{'forma':'f'},True,implicit)
        self.assertEqual(M.merge170([found],implicit)[0],{'f':1})
    def test_dual(self):
        def proc(t):return NS(returncode=0,stdout=base64.b64encode(json.dumps([dict(text=t)]).encode()))
        with patch.object(M,'flag15',return_value=Path(__file__)),patch.dict(os.environ,{'SystemRoot':'mock'}),patch.object(M._reader15,'read',return_value=[dict(text='Forma x 3')]),patch.object(M.subprocess,'run',return_value=proc('Forma x 7')):
            ev={};self.assertEqual(M.image165(b'fake',{'forma':'f'},evidence=ev)[0],{'f':0})
            self.assertEqual(ev['engine'],'ONNX+Windows')
    def test_disagree_relic(self):
        with patch.object(M,'flag15',return_value=Path(__file__)),patch.object(M,'winrows17',return_value=[dict(text='Lith A2')]),patch.object(M._reader15,'read',return_value=[dict(text='Lith A1')]):
            self.assertTrue(M.read17(b'nodata')[2])
    def test_paste_text(self):
        self.a.root.grab_current.return_value=None
        with patch.object(M,'lumen_image_clip',return_value=False):self.assertIsNone(M.paste17(self.a))
    def test_cards(self):
        from PIL import Image
        im=Image.new('RGB',(800,410),'black');b=io.BytesIO();im.save(b,'PNG')
        self.assertEqual(set(M.preview17(b.getvalue(),[('a',100,260,125,24),('b',430,260,125,24)])),{'a','b'})
        self.assertTrue(M.focus17(b.getvalue()).startswith(b'\x89PNG'))
    def test_remembered_listing(self):
        a=self.a;v=a.vision
        a.fusion.accepted['c']=[1,int(time.time())]
        M.observe17(v)
        with M.sqlite3.connect(v.path) as db:db.execute('update observed17 set first=1')
        v.orders=[];v.recalc()
        self.assertEqual(M.forgotten17(v),{'c'})
        a.api.sync_ok=False;self.assertEqual(M.forgotten17(v),set())
    def test_partial_readback(self):
        a=self.a;fake=a.api.close_checked.side_effect
        def uncertain(o,q):
            tx=fake(o,q);a.api.close_verified17=False;return tx
        a.api.close_checked.side_effect=uncertain
        M.commit17(a,'test',[sale('a'),sale('b')])
        self.assertEqual(a.api.close_checked.call_count,1)
        self.assertEqual([x[0] for x in a.fusion.accepted.values()],[4,5])
    def test_three_pastes_and_sale(self):
        a=self.a;v=a.vision;a.page='Stock';v.alias={'forma':'a'}
        a.stock_page=Mock();a.stock_page.valid.return_value=True
        v.task=lambda fn,done:done(fn(lambda:False))
        v.note=Mock()
        def sync(_):
            v.orders=a.mine;v.synced=time.time();v.recalc()
        a.stock_page.sync.side_effect=sync
        def read(p,lookup,evidence):
            evidence['digest']='same';return {'a':6},'test'
        with patch.object(M,'image165',side_effect=read),patch.object(a.fusion,'redraw_stock'):
            for i in range(3):v.stock_image165(True);self.assertEqual(a.fusion.available('a'),3)
            M.sold173(a,v.key(),'sale1',{'a':1},1)
            self.assertEqual(a.fusion.accepted['a'][0],5)
            v.stock_image165(True)
            self.assertIn('a',a.fusion.seen)
            self.assertIsNone(a.fusion.available('a'))
    def test_twenty(self):
        def read(p,lookup,evidence):
            return {'a':6,'item'+str(p):1},'ok'
        with patch.object(M,'image165',side_effect=read):
            result=M.batch16(list(range(20)),{},None,'x',lambda:False)
        self.assertEqual(len(result[0]),21)
        self.assertEqual(result[0]['a'],6)
    def test_paste_relic(self):
        a=self.a;v=a.vision;a.root.grab_current.return_value=None
        v.w=True;v.open=Mock();v.relicquery=Mock();v.note=Mock();v.report=Mock()
        v.task=lambda fn,done:done(fn(lambda:False))
        with patch.object(M,'lumen_image_clip',return_value=True),patch.object(M,'clip17',return_value=b'png'),patch.object(M,'read17',return_value=(['Lith A1 Radieuse'],'test',False)):
            M.paste17(a)
        v.relicquery.set.assert_called_once_with('Lith A1')
        self.assertIn('Radieuse',v.report.call_args.args[1])
    def test_conflict_profile(self):
        a=self.a;v=a.vision;v.alias={'forma':'a'}
        def run(fn,done):
            res=fn(lambda:False);a.api.user_id='other';v.reset();done(res)
        v.task=run
        with patch.object(M,'image165',return_value=({'a':10},'test')):
            v.stock_image165(True)
        self.assertEqual(a.fusion.accepted['a'][0],5)
    def test_panels(self):
        for width,height in [(1024,640),(1920,1080)]:
            with self.subTest(width=width):self.panels18(width,height)
    def panels18(self,width,height):
        self.a.root.winfo_width.return_value=self.a.root.winfo_screenwidth.return_value=width
        self.a.root.winfo_height.return_value=height
        a=self.a;a.root.grab_current.return_value=None
        a.atlas_repository=NS(index={'records':{'a':dict(category='Ressources',name='Forma'),'b':dict(category='Armes',name='Paris')}})
        a.wf_journal=Mock();a.wf_journal.valid.return_value=False
        a.nav={};a.tree=Mock();a.tree.return_value.get_children.return_value=();a.thumbs=Mock();a.origin.db=None
        a.catalogue_images=lambda m:[];a.font17=0;a.cpu156=NS(recent=0,playing=False)
        with patch.object(M,'tk') as tk,patch.object(M,'ttk'),patch.object(M,'menu166'):
            tk.StringVar.return_value.get.return_value='';tk.BooleanVar.return_value.get.return_value=False
            for fn in (M.money17,M.gallery17,M.timeline17,M.search17,M.past17,M.preference17):
                fn(a);self.assertIsNotNone(a.panel17)
                if fn==M.gallery17:
                    cols=a.panel17.body.columnconfigure.call_args_list[-3:]
                    self.assertEqual(sum(call.kwargs['weight'] for call in cols),2 if width<1140 else 3)
                    rows=a.panel17.body.rowconfigure.call_args_list[-2:]
                    self.assertEqual(sum(call.kwargs['weight'] for call in rows),1 if height<680 else 2)
                a.panel17.close()
            M.search17(a,'Maîtrise');M.search17(a,'Ressources')
            a.panel17.close()
    def test_daily_counter(self):
        a=self.a;h=a.history
        h.db.execute("INSERT INTO atlas_profiles VALUES('test',10,0)")
        def left():return M.income16(a)[2]
        self.assertEqual(left(),10)
        h.add('test','a',dict(id='sale'),4,5,20)
        self.assertEqual(left(),9)
        h.add('test','a',dict(id='sale'),4,5,20)
        self.assertEqual(left(),9)
        h.trade_record('test',dict(id='purchase'))
        self.assertEqual(left(),8)
        h.add('other','a',dict(id='other'),1,5,5)
        self.assertEqual(left(),8)
        h.db.execute('INSERT INTO atlas_offsets VALUES(?,?,?)',('test',M.trade_today(),2))
        h.add('test','b',dict(id='external'),1,8,8,'Déclarée')
        self.assertEqual(left(),5)
        h.delete_profit('test','sale')
        self.assertEqual(left(),5)
    def test_midnight_and_legacy(self):
        h=self.a.history
        stamps=['2027-01-02T00:30:00+01:00','2027-01-02T01:00:00+01:00','2027-01-01T23:59:59.999999Z']
        for i,stamp in enumerate(stamps):h.add('test','a',dict(id=str(i),createdAt=stamp),1,5,5)
        h.db.execute("DELETE FROM atlas_trades WHERE tx='0'")
        for day,n in [('2027-01-01',2),('2027-01-02',1)]:
            self.assertEqual(h.trade_status('test',day)[2],n)
            self.assertEqual(M.profits_summary(h.profit_rows('test'),day)[0],(n,5*n))
        h.init_trades()
        self.assertEqual(h.trade_status('test','2027-01-01')[2],2)
    def test_grouped_restart(self):
        h=self.a.history
        for i in range(3):h.add('test','a',dict(id=str(i)),1,8,8,grouped=i>0)
        self.assertEqual(h.trade_status('test',M.trade_today())[2],1)
        self.assertEqual(M.profits_summary(h.profit_rows('test'),M.trade_today())[0],(3,24))
        h.init_trades();self.assertEqual(h.trade_status('test',M.trade_today())[2],1)
    def test_close_day(self):
        h=self.a.history
        h.add('test','a',dict(id='x',createdAt='2026-01-01T10:00:00Z',closedAt='2027-01-01T10:00:00Z'),2,8,16)
        self.assertEqual(h.trade_status('test','2027-01-01')[2],1)
        self.assertEqual(h.trade_status('test','2026-01-01')[2],0)
    def test_market_navigation(self):
        captions={key:label for section,links in M.V14_SECTIONS for key,label,icon in links}
        self.assertEqual((captions['Acheter'],captions['Vendre']),('Acheteur','Vendeur'))
    def test_atlas_dispatch(self):
        for text,kind,dest in [('Ouvre le wiki FR','page','WIKI'),('Mon stock','page','Stock'),('Ouvre mes annonces','page','Suivi des ventes'),('Vendeur','page','Vendre'),('Fissures','tools',0),('Reliques','tools',3),('Builds','mode','Builds'),('Nova Prime','search','Nova Prime')]:
            self.assertEqual(M.destination177(text),(kind,dest))
        self.assertTrue(M.destination177('wiki fr Nova')[1].startswith(M.WIKI_FR_HOME))
    def test_wiki_position(self):
        links=list(M.V14_SECTIONS[0][1]);names=[k for k,t,i in links]
        self.assertEqual(names[names.index('Outils')+1],'WIKI')
        self.assertTrue(M.wiki_navigation_allowed(M.WIKI_FR_HOME))
    def test_empty_atlas(self):
        a=self.a;a.show=Mock();M.route_atlas177(a,'  ');a.show.assert_not_called()
        M.route_atlas177(a,'Acheteur');a.show.assert_called_once_with('Acheter')
    def offers(self,prices):
        return [dict(id=str(i),kind='riven',weapon='lex',direct=True,closed=False,visible=True,private=False,mod_name='Visican',seller_id='s'+str(i),rank=8,rerolls=3,attributes=[('critical_chance',100,True),('damage',110,True),('zoom',-30,False)],buyout_price=n,platinum=n) for i,n in enumerate(prices)]
    def estimate(self,rows):
        ref=dict(self.offers([1])[0],id='ref')
        return M.adaptive_riven_market_stats(rows,dict(slug='lex'),reference=ref,own_id='own')
    def test_outliers(self):
        rows=self.offers([1,100,110,120,130,140,8000])
        stats=self.estimate(rows)
        self.assertEqual((stats['suggest'],stats['filtered'],stats['count']),(120,2,5))
        self.assertEqual(self.estimate(rows[::-1])['suggest'],120)
        self.assertIn('120 PL',M.adaptive_riven_note(stats,True))
    def test_anonymous_price(self):
        rows=self.offers([100,110,120]+[5]*20)
        for row in rows[3:]:row["seller_id"]=""
        self.assertEqual(self.estimate(rows)["suggest"],110)
    def test_seller_spam(self):
        rows=self.offers([100,110,120]+[5]*20)
        for r in rows[3:]:r['seller_id']='s3'
        self.assertEqual(self.estimate(rows)['suggest'],110)
        for r in rows:r['seller_id']='same'
        self.assertIsNone(self.estimate(rows)['suggest'])
    def test_exclusions(self):
        rows=self.offers([110,120,130,1,1,1,1,1,1,1])
        for r,kw in zip(rows[3:],[dict(closed=True),dict(seller_id='own'),dict(weapon='other'),dict(private=True),dict(direct=False),dict(auction_paused=True),dict(rerolls=0)]):r.update(kw)
        self.assertEqual(self.estimate(rows)['suggest'],120)
        self.assertEqual(self.estimate(rows)['count'],3)
    def test_weak_signal(self):
        for values in ([55],[100,110],[20,110,890]):
            stats=self.estimate(self.offers(values))
            self.assertIsNone(stats['suggest'])
            self.assertIn('saisie manuelle',M.adaptive_riven_note(stats))
    def test_fixed_channels(self):
        rows=self.offers([50,55,60,65,70,75,80,85,90])
        ref=dict(rows[0],id='ref')
        self.assertEqual(self.estimate(rows)['suggest'],70)
        self.assertEqual(M.riven_quote(rows,ref,'fixed','own','user')[0],70)
        self.assertEqual(M.riven_market_stats(rows,ref)['suggest'],70)
        self.assertEqual(M.riven_name_market_stats(rows,'Visican',dict(slug='lex'))[0]['suggest'],70)
    def test_no_mix(self):
        rows=self.offers([90,100,110])
        for r in rows:r.update(direct=False,starting_price=75,top_bid=88,top_bid_known=True)
        ref=dict(rows[0],id='ref')
        self.assertIsNone(M.riven_quote(rows,ref,'fixed','own','user'))
        self.assertEqual(M.riven_quote(rows,ref,'start','own','user')[0],75)
        self.assertEqual(M.riven_quote(rows,ref,'bid','own','user')[0],88)
        self.assertIsNone(M.riven_quote(rows,ref,'bid','own','user',['1']))
    def test_no_effect_match(self):
        rows=self.offers([100,110,120])
        for r in rows:r['attributes']=[('fire_rate',90,True)]
        self.assertIsNone(self.estimate(rows)['suggest'])
    def test_vote18(self):
        for tie,extra,expected in [([1,2],2,2),([1,2],3,0),([7,7],9,0),([0,2],2,2)]:
            out=M.vote18([{'a':n} for n in tie],{'a':extra})
            self.assertEqual(M.merge170(out)[0]['a'],expected)
    def test_rank18(self):
        self.assertEqual([M.rank18([90,90,25,None],n) for n in (90,25,None)],['N° 1','N° 3','Non coté'])
    def test_liquid18(self):
        s=dict(suggest=22,observed18=list('abcdef'))
        self.assertIn('40%',M.liquidity18(s,list('abcgh')))
        self.assertIn('indéterminée',M.liquidity18({},[]))
    def test_grade18(self):
        rows=self.offers(range(101,108));ref=dict(rows[0],id='ref',attributes=[('critical_chance',120,True),('damage',143,True),('zoom',-19,False)])
        self.assertEqual(M.grade18(ref,rows)[0],'S+')
        self.assertFalse(M.grade18(ref,rows[:4])[0])
        self.assertFalse(M.grade18(dict(ref,weapon='other'),rows)[0])
        self.assertFalse(M.grade18(ref,rows[:1]*9)[0])
        self.assertEqual(M.grade18(rows[0],rows)[0],'B')
    def test_scenarios18(self):
        s=self.estimate(self.offers(range(100,109)))
        self.assertIn('Équilibré 104',M.outlook18(s))
        self.assertEqual(M.outlook18(dict(s,suggest=None)),'')
    def test_batch18(self):
        self.assertIn('24 → 30 PL (+6 PL)',M.batch18([(order('a'),10),(dict(order('b'),type='buy'),1)]))
    def test_sets18(self):
        v=self.a.vision;v.sets={'a_set':{'a':3,'b':2}}
        self.assertEqual(M.finish18(v,'a'),'a_set')
        self.assertIsNone(M.finish18(v,'b'))
        self.a.fusion.seen={'b':[4,0]}
        self.assertIsNone(M.finish18(v,'a'))
        self.assertEqual(M.roots18({'lex_prime_blueprint':2},{'lex_prime_set','m_prime_set'}),{'lex_prime_set'})
    def test_natural18(self):
        for q,o in [('combien vaut mon stock',('value','')),('Montre-moi mes Prime qui ne sont pas en vente',('free','prime')),('mon stok',('page','Stock')),('Fissurres',('tools',0)),('Lex Prime',('search','Lex Prime'))]:
            self.assertEqual(M.destination177(q),o)
    def test_graph18(self):
        a=self.a;v=a.vision;M.quotes16(a)
        M.savequote16(v,v.key(),'a',dict(mean=50))
        M.savequote16(v,v.key(),'a',dict(mean=70))
        M.savequote16(v,'other','a',dict(mean=42))
        self.assertEqual([v for t,v in M.trend18(a,'a')],[70])
    def test_eco18(self):
        from collections import OrderedDict
        cache=OrderedDict((i,i) for i in range(220))
        app=NS(cpu156=NS(playing=True,pressure=False),thumbs=NS(cache=cache,riven_cache={},fallback_cache={},visible_keys={219}))
        M.eco18(app);self.assertLessEqual(len(cache),180);self.assertIn(219,cache)
    def test_dashboard18(self):
        a=self.a;M.quotes16(a)['a']=(time.monotonic(),dict(mean=15))
        p=Mock();p.valid.return_value=True;p.table.return_value.insert.side_effect=['a','b']
        with patch.object(M,'Panel17',return_value=p),patch.object(M,'chart18'),patch.object(a,'label',Mock()):
            M.portfolio18(a)
        self.assertIn('30.0 PL sur 1/2',p.info.config.call_args.kwargs['text'])
        self.assertEqual(p.table.return_value.insert.call_count,2)
    def test_ocr18(self):
        if not M.tesspath18():self.skipTest('Tesseract absent')
        from PIL import Image,ImageDraw,ImageFont
        font=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
        if not font.exists():self.skipTest('Police absente')
        im=Image.new('RGB',(800,240),'white');d=ImageDraw.Draw(im);b=io.BytesIO()
        for i,t in enumerate(('Inventaire','Objet Fictif x 4','Autre Objet x 7')):d.text((40,24+i*70),t,font=ImageFont.truetype(str(font),36),fill='black')
        im.save(b,'PNG');rows=M.tess18(b.getvalue())
        self.assertEqual(M.origin_inventory(rows,{'objetfictif':'a','autreobjet':'b'}),{'a':4,'b':7})
    def test_safeguard18(self):
        target=Path(self.tmp.name)/'wma.pyw'
        target.write_bytes(b'a=1')
        M.replace15(target,b'a=1',b'b=2');M.restore15(target)
        self.assertEqual(target.read_bytes(),b'a=1')
        target.with_suffix('.pyw.bak').write_bytes(b'z=3')
        with self.assertRaises(ValueError):M.restore15(target)
    def test_compare_grade181(self):
        rows=self.offers(range(100,107))
        cols=[['Lex Visican','+130,5 % Chance critique','+125 % Dégâts','−15 % Zoom'],['+80% Critical chance','+90% Damage','-50% Zoom']]
        for prices in (True,False):
            t=M.compare181(cols,dict(slug='lex'),rows,8,'me','me',prices)
            self.assertIn('Gauche  ·  S+',t)
            self.assertIn('Droite  ·  D',t)
        self.assertIn('Non noté',M.compare181(cols,dict(slug='lex'),rows,4,'me','me',False))
    def test_own181(self):
        rows=self.offers(range(100,105))
        ref=dict(rows[0],id='ref')
        self.assertEqual(M.performance181(ref,rows,'lex','','own'),'B')
        self.assertIn('Non noté',M.performance181(ref,rows,'lex','','s0'))
    def test_uncertain181(self):
        rows=self.offers(range(100,107))
        self.assertIsNone(M.parse181(['+11% Dégâts','+55% inconnu'],'lex',8,rows))
        self.assertIsNone(M.parse181(['+11% Dégâts','+55% Dégâts'],'lex',8,rows))
        self.assertEqual(M.parse181(['Rang 3','+11% Dégâts','+55% Chance critique'],'lex',8,rows)['rank'],3)
    def test_sale181(self):
        w=Mock(estimate_value=None,busy=False,estimate_auto_apply=True)
        w.draft.return_value=dict(item=dict(name='Visican',mod_rank=8,mastery_level=10,re_rolls=1))
        w.weapon=dict(slug='lex')
        M.RivenPublishDialog.next_step(w)
        w.estimate.assert_called_once();w.show_step.assert_called_with(2)
        self.assertFalse(w.estimate_auto_apply);w.price.set.assert_not_called();w.submit.assert_not_called()
        w.estimate_value=120
        M.RivenPublishDialog.next_step(w)
        w.estimate.assert_called_once()
    def test_buyer182(self):
        import random
        rng=random.Random(18)
        rows=self.offers(range(100,190))
        for i,r in enumerate(rows):
            r.update(seller_id='s'+str(i%16),rank=7+i%3%2,attributes=[('critical_chance',rng.randint(80,115),True),('damage',rng.randint(90,130),True),('zoom',-rng.randint(25,34),False)])
        rows[0]['direct']=False
        grades=M.buyer182(rows,'lex','user','s3')
        pool=[r for r,_ in M.riven_estimate_eligible(rows,'lex','user','s3')]
        self.assertNotEqual(grades['0'][0],'—')
        for r in rows:self.assertEqual(grades[r['id']][0],M.grade18(r,pool)[0] or '—')
    def test_limits182(self):
        rows=self.offers(range(100,105))
        self.assertEqual(M.buyer182(rows,'lex','','own')['0'][0],'—')
        rows=self.offers(range(100,106))
        self.assertEqual(M.buyer182(rows,'lex','','own')['0'][0],'B')
        rows[1]['private']=True
        self.assertEqual(M.buyer182(rows,'lex','','own')['0'][0],'—')
    def test_purchase_table182(self):
        a=self.a;rows=self.offers(range(100,106))
        for r in rows:r.update(name='Lex Visican',status='online',seller=r['seller_id'],mastery=10)
        a.riven_rows=rows;a.riven_weapon={'slug':'lex'};a.riven_snapshot=True
        a.visible_riven_rows=lambda:rows[:1];a.riven_summary=Mock();a.riven_attrs=Mock();a.riven_pages=Mock()
        a.render_riven_offers()
        self.assertEqual(a.riven_pages.call_args.args[0][0][1][1],'B')
        self.assertIn('Performance B',M.buyer_note182(a,rows[0]))
    def test_clipboard182(self):
        a=self.a;a.riven_snapshot=False;a.sound=Mock()
        a.selected_riven_row=lambda:{'id':'x','rank':8}
        a.buyer_grades182={'x':('S+','')}
        with patch.object(M,'riven_contact_message',return_value='/w test'):
            a.copy_riven_buy()
        a.root.clipboard_append.assert_called_once_with('/w test')
        self.assertIn('S+',a.status.set.call_args.args[0])
    def test_commands19(self):
        for text,kind in [('Que me manque-t-il pour fabriquer Wisp Prime ?','collection'),('historique lumen','memory'),('mes rivens','rivens'),('diagnostic OCR','lab'),('paramètres Lumen','settings'),('Exporter mon stock','export'),('prix Lex Prime','')]:
            self.assertEqual(M.command19(text)[0],kind)
        self.assertEqual(M.command19('Il me manque quoi pour fabriquer Wisp Prime ?')[1],'Wisp Prime')
    def test_suggest19(self):
        items=[('lexprime','Lex Prime','Marché')]
        self.assertFalse(M.suggestions19('   ',items))
        self.assertEqual(M.suggestions19('Lex prme',items)[0][0],'Lex Prime')
        self.assertEqual(M.suggestions19('Mes anno',items)[0][0],'Mes annonces')
        self.assertLessEqual(len(M.suggestions19('a',items)),6)
    def test_surface19(self):
        a=self.a;a.catalog=[];a.entry=Mock();a.label=Mock()
        with patch.object(M,'tk') as tk,patch.object(M,'dispatch19') as send:
            q=tk.StringVar.return_value;q.get.return_value=''
            M.landing177(a)
            cb=q.trace_add.call_args.args[1];results=tk.Listbox.return_value
            results.place.assert_not_called();tk.Button.assert_not_called()
            q.get.return_value='Mon stock';cb();tk.Frame.return_value.after.call_args.args[1]()
            results.place.assert_called_once();send.assert_not_called()
            keys={c.args[0]:c.args[1] for c in a.entry.return_value.bind.call_args_list}
            keys['<Return>'](None);send.assert_called_once_with(a,'Mon stock')
            q.get.return_value='';cb();results.place_forget.assert_called()
            self.assertEqual(results.place.call_count,1)
    def test_unknown19(self):
        output=list(M.collection_rows19({'s':{'a':2,'b':3,'c':1}},{'a':1,'b':4}))
        self.assertEqual(output,[('s',4,6,{'a':1},['c'])])
        self.assertFalse(list(M.collection_rows19({'s':{'a':0}},{})))
    def test_snap19(self):
        self.assertEqual(M.snapshot19(self.a)['a'],5)
        self.a.fusion.seen['a']=[7,0]
        self.assertIsNone(M.snapshot19(self.a)['a'])
        self.assertEqual(list(M.compare19({'a':3,'b':1},{'a':2,'c':7})),[('a',3,2,'-1'),('b',1,None,'Absent du relevé'),('c',None,7,'Nouveau relevé')])
    def test_csv19(self):
        data=M.export_bytes19([['=HYPERLINK(1)','x;y','é',None,2]],False).decode('utf-8-sig')
        self.assertTrue(data.startswith("'="));self.assertIn('"x;y";é;;2',data)
    def test_excel19(self):
        import zipfile,xml.etree.ElementTree as ET
        raw=M.export_bytes19([['<Équipement>','Libre'],['=2+2',5]],True)
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            for file in z.namelist():ET.fromstring(z.read(file))
            self.assertNotIn(b'<f>',z.read('xl/worksheets/sheet1.xml'))
    def test_ocr_confidence19(self):
        for engine,expected in [('Windows 2','Lecture unique'),('ONNX','Concordant')]:
            self.assertEqual(M.confidence19('a',2,[('Windows 1',{'a':2}),(engine,{'a':2})]),expected)
        self.assertEqual(M.confidence19('a',2,[('Windows',{'a':3})]),'Désaccord')
    def test_grades19(self):
        rows=self.offers(range(100,125));ref=rows[0];ref['attributes']=[('critical_chance',120,True),('damage',143,True),('zoom',-19,False)]
        g,details=M.grade18(ref,rows)
        self.assertEqual(g,'S++');self.assertEqual(M.buyer182(rows,'lex','','own')['0'][0],g)
        self.assertTrue(all(x.startswith('S++') for x in details))
        self.assertEqual(M.grade18(ref,rows[:10])[0],'S+')
    def test_book19(self):
        a=self.a;row=self.offers([100])[0];row.update(seller='private',token='not stored')
        M.save_riven19(a,row,'B');M.save_riven19(a,row,'B')
        records=M.rows17(a,'riven19');self.assertEqual(len(records),1)
        self.assertFalse({'seller','token','seller_id'}&records[0][2].keys())
    def test_strategy19(self):
        ref=dict(weapon='lex',attributes=[('critical_damage',100,True),('critical_chance',95,True),('multishot',-5,False)])
        notes=M.strategy19(ref,dict(records={'x':dict(riven_slugs=['lex'],name='Lex',row=dict(disposition=1.1))}))
        self.assertEqual(len(notes),3)
    def test_relics19(self):
        a=self.a;a.catalog=[]
        self.assertEqual(M.relic_index19(a,{'Lex Prime':[['Lith A1',11,20]]})[0][1:],('Lith A1','Lex Prime',11,20))
    def test_panels19(self):
        a=self.a;a.root.winfo_screenwidth.return_value=1100;a.catalog=[];a.tree=Mock();a.label=Mock();a.button=Mock();a.entry=Mock()
        a.thumbs=Mock();a.cpu156=NS(report=lambda:[],recent=None,playing=False);a.lumen_stalls=[];a.job=Mock()
        a.tree.return_value.get_children.return_value=()
        with patch.object(M,'tk') as tk,patch.object(M,'ttk') as ttk:
            tk.StringVar.return_value.get.return_value='';ttk.Combobox.return_value.current.return_value=0
            for fn in (M.book19,M.relics19,M.collection19,M.lab19,M.health19,M.trash19,M.archive19):
                fn(a);self.assertIsNotNone(a.panel17);a.panel17.close()
    def test_trash19(self):
        a=self.a
        with patch.object(M.simpledialog,'askinteger',return_value=0):
            a.fusion.verify('a')
        self.assertEqual(M.rows17(a,'trash19')[0][2],5)
        self.assertNotIn('a',a.fusion.accepted)
    def test_nav19(self):
        a=self.a;a.show=lambda page:setattr(a,'page',page)
        a.page='Stock';nav=M.LumenNavigation(a)
        old=nav.snapshot();a.show('Accueil');nav.push(old)
        nav.back();self.assertEqual(a.page,'Stock')
        nav.back(None,True);self.assertEqual(a.page,'Accueil')
        nav.back();old=nav.snapshot();a.show('Messages');nav.push(old)
        nav.back(None,True);self.assertEqual(a.page,'Messages')
    def test_preferences19(self):
        self.a.interface19={'key':'F2','accent':'Ambre','widths':{'xyz':[60,80]}}
        M.store19(self.a);self.assertEqual(M.prefs19(),self.a.interface19)
        M.history_path().with_name('interface19.json').write_text('bad')
        self.assertEqual(M.prefs19(),{})
    def test_lab19(self):
        from PIL import Image,ImageDraw,ImageFont
        font=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
        if not font.exists() or not M.tesspath18():self.skipTest('Tesseract ou police manquante')
        im=Image.new('RGB',(800,240),'white');d=ImageDraw.Draw(im);b=io.BytesIO()
        for i,t in enumerate(('Inventaire','Objet Fictif x 4','Autre Objet x 7')):d.text((40,24+i*70),t,font=ImageFont.truetype(str(font),36),fill='black')
        im.save(b,'PNG')
        with patch.object(M,'flag15',return_value=Path(self.tmp.name)/'absent'):
            found,why,ev,ms=M.scan19(b.getvalue(),{'objetfictif':'a','autreobjet':'b'})
        self.assertEqual(found,{'a':4,'b':7});self.assertTrue(ev['trace19']);self.assertGreater(ms,0)
    def test_dedup19(self):
        self.assertEqual(M.confidence19('x',2,[('Windows 1',{'x':1}),('Windows 2',{'x':2})]),'Désaccord')
    def test_restore19(self):
        a=self.a
        with patch.object(M.simpledialog,'askinteger',return_value=0):a.fusion.verify('a')
        panel=Mock();panel.valid.return_value=True;panel.table.return_value.selection.return_value=['a']
        with patch.object(M,'Panel17',return_value=panel),patch.object(M.messagebox,'askyesno',return_value=True):
            M.trash19(a);panel.action.call_args.args[1]()
        self.assertEqual(a.fusion.seen['a'][0],5);self.assertIsNone(a.fusion.available('a'))
        a.fusion.reload();M.reconcile167(a.vision,a.fusion)
        self.assertIn('a',a.fusion.seen)
        self.assertNotIn('a',a.fusion.accepted)
        with patch.object(M.simpledialog,'askinteger',return_value=5):a.fusion.verify('a')
        self.assertEqual(a.fusion.available('a'),2)
    def test_preview191(self):
        a=self.a;a.quoteOwner16=a.vision.key();a.quotes16={'a':(time.monotonic(),{'mean':12.5})}
        self.assertIn('Dispo 2',M.preview191(a,'a'))
        self.assertIn('12.5 PL',M.preview191(a,'a'))
        a.vision.orders=None;a.quoteOwner16='elsewhere'
        self.assertEqual(M.preview191(a,'a'),'')
    def test_terms191(self):
        self.assertIn(('Lex Prime','Marché'),M.suggestions19('prime lex',[('lexprime','Lex Prime','Marché')]))
    def test_batch191(self):
        a=self.a;v=a.vision;v.task=lambda fn,done:done(fn(lambda:False))
        a.page='Stock';a.stock_page=Mock();v.note=Mock();v.alias={'forma':'a'}
        M.log17(a,'capture','old',True)
        def read(p,lookup,evidence):
            evidence['digest']=p.decode()
            return {b'old':{'a':4},b'new':{'b':7},b'both':{'a':8,'b':9}}[p],'ok'
        with patch.object(M,'image165',side_effect=read),patch.object(a.fusion,'redraw_stock'):
            v.stock_image165(True,[b'old',b'new'])
            self.assertEqual(a.fusion.seen['b'][0],7)
            self.assertEqual(a.fusion.seen['a'][0],0)
            v.stock_image165(True,[b'both',b'old'])
            self.assertEqual(a.fusion.seen['a'][0],8)
            self.assertEqual(a.fusion.seen['b'][0],9)
    def test_picture192(self):
        q=M.QLocal.__new__(M.QLocal);q.process=None;q.mode='CPU';q.shutdown=M.threading.Event()
        q.verify=Mock(side_effect=lambda n:n);q.missing=lambda:[];q.unpack=lambda x:x
        def launch(*args):
            q.ready_main=True;q.process=Mock();q.process.poll.return_value=None
        q.launch=Mock(side_effect=launch)
        stop=M.threading.Event()
        q.ensure(stop);q.ensure(stop)
        self.assertEqual(q.launch.call_count,1)
        self.assertIsNone(q.launch.call_args.args[2]);q.verify.assert_called_once_with(M.QMODEL)
        q.ensure(stop,True);self.assertEqual(q.launch.call_args.args[2],M.QVISION)
        q.ensure(stop);self.assertIsNone(q.launch.call_args.args[2])
        q.missing=lambda:[M.QVISION]
        with self.assertRaises(ValueError):q.ensure(stop,True)
    def test_idle192(self):
        q=NS(limited=False,playing=False,free_ram=13*M.GIB,followups=2)
        self.assertEqual(M._idle_limit(q),90)
        q.playing=True;self.assertEqual(M._idle_limit(q),20)
        q.limited=True;self.assertEqual(M._idle_limit(q),10)
    def test_stream192(self):
        items=[('lexprime','Lex Prime','Marché')]+[(f'prime{i}',str(i),'Atlas') for i in range(6000)]
        for term in ('prime','Lex prme','lex','prime lex'):
            self.assertEqual(M.suggestions19(term,items),M.suggestions19(term,lambda:iter(items)))
    def test_select193(self):
        q=M.QLocal.__new__(M.QLocal);q.process=None;q.mode='CPU';q.shutdown=M.threading.Event()
        q.verify=Mock(side_effect=lambda n:n);q.missing=lambda:[];q.unpack=lambda x:x
        def launch(*args):
            q.ready_main=True;q.process=Mock();q.process.poll.return_value=None
        q.launch=Mock(side_effect=launch);q.light193=True
        stop=M.threading.Event()
        with patch.object(M,'lite_ready193',return_value=True):
            q.ensure(stop);self.assertEqual(q.launch.call_args.args[1:3],(M.QLITE,None))
            q.playing=True;q.ensure(stop);self.assertEqual(q.launch.call_count,2)
            q.ensure(stop,True);self.assertEqual(q.launch.call_args.args[1:3],(M.QMODEL,M.QVISION))
            q.ensure(stop);self.assertEqual(q.launch.call_args.args[1],M.QLITE)
        with patch.object(M,'lite_ready193',return_value=False):
            q.ensure(stop);self.assertEqual(q.launch.call_args.args[1],M.QMODEL)
    def test_memory193(self):
        q=NS(playing=False,free_ram=8*M.GIB)
        self.assertFalse(M.lean193(q));q.playing=True;self.assertTrue(M.lean193(q))
        q.playing=False;q.free_ram=4*M.GIB;self.assertTrue(M.lean193(q))
        self.assertNotIn(M.QLITE,M.QBASE)
        self.assertEqual(M.QFILES[M.QLITE][0],1280835840)
    def test_install193(self):
        q=Mock();q.lock=M.threading.Lock();q.home=Path(self.tmp.name);q.shutdown=M.threading.Event();q.pause_load=M.threading.Event()
        q.light193=False
        with patch.object(M,'q_fetch',side_effect=InterruptedError):
            M.lite_install193(q);self.assertFalse(q.light193);self.assertFalse(q.busy)
        with patch.object(M,'q_fetch') as fetch:
            M.lite_install193(q);self.assertTrue(q.light193);self.assertFalse(q.busy)
            self.assertEqual(fetch.call_args.args[0],M.QLITE);q.save.assert_called_once()
    def test_direct_game193(self):
        token=object()
        q=NS(shutdown=M.threading.Event(),mode='Auto',playing=True,deep=False,cancel=M.threading.Event(),busy_answer=False,history=[],ensure=Mock())
        p=NS(token=token,answer=Mock(),tabs=Mock(),slugs=['a'],price='12 PL · annonces publiques',base='Lex',r={'name':'Lex','id':'a','category':'Armes'},pending=False,core_route='',connected='',paths=[],targets=[],links=[])
        a=NS(api=NS(user='test'),qengine=q)
        h=NS(smart_job=token,nexus=p,app=a,alive=lambda:True,hint=Mock(),state={})
        with patch.object(M,'q_enabled',return_value=True),patch.object(M,'recall_owner',return_value='u'),patch.object(M,'q_account',return_value=''),patch.object(M,'q_more_account',return_value=''),patch.object(M,'_stream_write'),patch.object(M,'lumen_needs_sources',return_value=False),patch.object(M,'core_report',return_value=''),patch.object(M,'q_inline'):
            M.q_dispatch(h,token,'prix lex')
            self.assertFalse(h.qwaiting);self.assertTrue(p.qfinished)
            self.assertIn('12 PL',q.history[-1][1]);q.ensure.assert_not_called()
    def boot194(self,approved=False,paused=False,mode='Auto',fail=False):
        home=Path(self.tmp.name)
        q=M.QLocal(home,home);q.mode=mode;q.approved=approved;q.cuda=False;q.semantic=False;q.wheel=None
        q.missing=lambda:[];q.auto194=not paused
        a=NS(qengine=q);calls=[]
        def fetch(n,p,stop,note):
            calls.append(n)
            self.assertTrue(q.downloading194)
            if fail:raise InterruptedError
            p.write_bytes(b'abc')
        with patch.object(M,'q_pack',return_value=None),patch.object(M,'q_fetch',side_effect=fetch),patch.dict(M.QFILES,{M.QLITE:(3,'')}),patch.object(M.threading,'Thread',side_effect=lambda **kw:NS(start=kw['target'])):
            M.q_boot(a);M.q_boot(a) if not fail else None
        self.assertFalse(q.busy)
        return calls,q
    def test_auto194(self):
        calls,q=self.boot194()
        self.assertEqual(calls,[M.QLITE]);self.assertTrue(q.light193)
        self.assertTrue(M.QLocal(q.home,q.home).light193)
    def test_approved194(self):
        calls,q=self.boot194(approved=True)
        self.assertEqual(calls,[M.QLITE]);self.assertTrue(q.light193)
    def test_off194(self):
        self.assertFalse(self.boot194(paused=True)[0])
        self.assertFalse(self.boot194(mode='Atlas seul')[0])
    def test_interrupt194(self):
        calls,q=self.boot194(fail=True)
        self.assertFalse(q.light193);self.assertFalse(q.downloading194)
        self.assertEqual(self.boot194()[0],[M.QLITE])
    def test_stream195(self):
        packet=b'WMA195\r\n20,10,40,18,TGV4\r\n65,10,65,18,UHJpbWU=\r\n-\r\nEND\r\n'
        rows=M.rows195(packet)
        self.assertEqual(M.rewards165(rows,{'lexprime':'lex'}),['lex'])
        with self.assertRaises(ValueError):M.rows195(packet[:-6])
        self.assertNotIn('ConvertTo-Json',M.png195())
        self.assertNotIn('CreateCopyFromBuffer',M.png195())
    def test_recovery195(self):
        for reward in (True,False):
            packet=b'WMA195\n20,10,60,18,Rm9ybWE=\n'+(b'' if reward else b'85,10,17,18,eA==\n110,10,17,18,Nw==\n')+b'-\nEND\n'
            responses=[NS(returncode=36),NS(returncode=34),NS(returncode=0,stdout=packet)]
            with patch.object(M,'flag15',return_value=Path('missing195')),patch.object(M.subprocess,'run',side_effect=responses):
                result=M.image165(b'fake',{'forma':'f'},reward)[0]
                self.assertEqual(result,['f'] if reward else {'f':7})
    def test_timeout195(self):
        v=self.a.vision;v.alias={'forma':'a'};v.w=Mock();v.note=Mock();v.cards=Mock()
        with patch.object(M.threading,'Thread'),patch.object(M.time,'monotonic',side_effect=[0,16]):
            v.reward_image165(True,b'fake');self.a.root.after.call_args.args[1]()
        self.assertFalse(v.busy);self.assertIn('trop longue',v.notice195)
    def test_fast195(self):
        v=self.a.vision;v.alias={'forma':'a'};v.w=Mock();v.note=Mock();v.cards=Mock();v.prices_for=Mock()
        with patch.object(M.threading,'Thread',side_effect=lambda **kw:NS(start=kw['target'])),patch.object(M,'image165',return_value=(['a'],'')):
            v.reward_image165(True,b'fake');self.a.root.after.call_args.args[1]()
        self.assertFalse(v.busy);self.assertEqual(v.keys,['a']);v.prices_for.assert_called_once_with(['a'],False)
    def test_badge195(self):
        self.assertEqual(M.inventory165([dict(text="Forma xX 7"),dict(text="Lex Prime x 3")],{"forma":"a","lexprime":"b"},True)[0],{"a":7,"b":3})
    def test_income196(self):
        a=self.a;h=a.history
        h.db.execute("INSERT INTO atlas_profiles VALUES('test',12,0)")
        h.add('test','Lex',{'id':'s'},1,100,100)
        self.assertEqual(M.income16(a)[:3],(100,100,11))
        self.assertEqual(h.purchase196('test','Forma',{'id':'b'},3,40,True),1)
        self.assertEqual(M.income16(a)[:3],(60,60,10))
        self.assertEqual(M.profits_summary(h.profit_rows('test'),M.trade_today())[0],(2,60))
        self.assertEqual(h.purchase196('test','Forma',{'id':'b'},3,40,True),0)
        h.init_trades()
        self.assertEqual(M.income16(a)[:3],(60,60,10))
        self.assertEqual(h.delete_profit('other','buy196:b'),0)
        self.assertEqual(h.delete_profit('test','buy196:b'),1)
        self.assertEqual(M.income16(a)[:3],(100,100,11))
    def test_bundle196(self):
        a=self.a;h=a.history
        h.db.execute("INSERT INTO atlas_profiles VALUES('test',5,0)")
        h.purchase196('test','Atlas',{'id':'a'},1,12,True)
        h.purchase196('test','Lex',{'id':'b'},2,8,True,True)
        self.assertEqual(M.income16(a)[:3],(-20,-20,4))
        h.delete_profit('test','buy196:b')
        self.assertEqual(M.income16(a)[:3],(-12,-12,4))
        self.assertEqual(h.reset_profits('test'),1)
        self.assertEqual(M.income16(a)[:3],(0,0,4))
    def test_market196(self):
        h=self.a.history;tx={'id':'m','closedAt':'2027-01-02T00:15:00+01:00'}
        h.trade_record('test',tx);h.purchase196('test','Lex Prime',tx,2,35)
        self.assertEqual(h.trade_status('test','2027-01-01')[2],1)
        self.assertEqual(h.trade_status('test','2027-01-02')[2],0)
        self.assertEqual(M.profits_summary(h.profit_rows('test'),'2027-01-01')[0],(1,-35))
        self.assertEqual(h.profit_entries('other'),[])
        self.assertEqual(h.rows('test'),[])
        h.delete_profit('test','buy196:m')
        self.assertEqual(h.trade_status('test','2027-01-01')[2],1)
    def test_validation196(self):
        h=self.a.history
        for n in (0,-1,'',True,2_000_000_001):
            with self.assertRaises(M.MarketError):h.purchase196('test','Lex',{'id':'m'},2,n,True)
        self.assertEqual(h.trade_status('test',M.trade_today())[2],0)
        self.assertFalse(h.profit_entries('test'))
    def test_graph196(self):
        c=Mock()
        M.bars196(c,[('a',-70),('b',0),('c',15)],700,125)
        self.assertEqual(c.create_rectangle.call_count,2)
        for call in c.create_rectangle.call_args_list:
            self.assertTrue(0<=call.args[1]<call.args[3]<125)
    def test_restart196(self):
        path=Path(self.tmp.name)/'restart.db'
        h=M.History(path);h.purchase196('test','Lex',{'id':'buy'},1,90,True);h.db.close()
        h=M.History(path);self.addCleanup(h.db.close)
        self.assertEqual(h.profit_entries('test')[0][1:4],('Lex',1,-90))
        self.assertEqual(h.trade_status('test',M.trade_today())[2],1)
    def test_preload_sql197(self):
        a=self.a;a.catalog=[];a.reference_db=M.PublicReferenceDB(Path(self.tmp.name)/'reference.sqlite')
        db=a.reference_db.connect()
        with db:db.execute("INSERT INTO game_index VALUES(?,?,?)",('local197','fr',json.dumps({'name':'Objet local 197','uniqueName':'local197','category':'Resources'})))
        db.close()
        callbacks=[];a.root.after=lambda delay,fn:callbacks.append(fn)
        with patch.object(M,'wiki_build_index',wraps=M.wiki_build_index) as build,patch.object(M,'atlas_extra_images') as art:
            M.preload197(a);M.preload197(a)
            repo=a.atlas_repository
            self.assertFalse(repo.ensure(a))
            limit=time.monotonic()+15
            while callbacks and time.monotonic()<limit:
                time.sleep(.025);callbacks.pop(0)()
            self.assertIsNotNone(repo.index,repo.error)
            self.assertEqual(repo.index['game_count'],1)
            self.assertIn('local197',repo.index['records'])
            self.assertFalse(a.warming197)
            self.assertFalse(repo.ensure(a))
            self.assertEqual(build.call_count,1);art.assert_not_called();repo.close()
    def test_safe197(self):
        a=self.a;a.safe19=True
        M.preload197(a)
        self.assertFalse(hasattr(a,'atlas_repository'))
    def test_late197(self):
        a=self.a;a.catalog=[]
        callbacks=[];a.root.after=lambda delay,fn:callbacks.append(fn)
        M.preload197(a)
        self.assertEqual(len(callbacks),1)
        repo=a.atlas_repository
        self.assertIsNone(repo.active)
        repo.close();callbacks.pop()()
        self.assertFalse(a.warming197);self.assertFalse(callbacks)
    def test_retry197(self):
        a=self.a;a.catalog=[{'slug':'test'}]
        callbacks=[];a.root.after=lambda delay,fn:callbacks.append(fn)
        with patch.object(M,'wiki_build_index',side_effect=ValueError),patch.object(M.threading,'Thread',side_effect=lambda **kw:NS(start=kw['target'])):
            M.preload197(a);callbacks.pop()()
            repo=a.atlas_repository
            self.assertTrue(repo.error);self.assertIsNone(repo.index)
            self.assertGreater(repo.retry_at,time.monotonic())
            repo.close()
if __name__=='__main__':unittest.main(verbosity=2)
