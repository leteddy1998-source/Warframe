import os,sys,json,time,subprocess,tempfile,threading,ctypes as ct
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
args=sys.argv[1:];sys.argv=sys.argv[:1]
import test_hors_ligne as qa
root=qa.HERE
def bridge(m,d):
    b=m.LumenGEP(d/'gep')
    try:
        b.share=True
        r=subprocess.run(['node',str(root/'boucle.js'),str(b.folder/'bridge.js')],capture_output=True,timeout=18)
        if r.returncode or b'6 HTTP 200' not in r.stdout:raise RuntimeError('transmission')
        stock=[];focus=[];chat=[]
        j=NS(contacts=[('TestUser',)],a=NS(api=NS(user='Local'),vision=NS(stock=stock.append,highlight=focus.append)),append_lines=lambda rows,k:chat.extend(rows))
        b.drain(j)
        if not (b.live and stock==[{'/Lotus/Test/A':(3,'MiscItems')}] and focus==[('/Lotus/Test/A',[])] and chat==[('TestUser','Exemple')] and len(b.wait)==1):raise RuntimeError('réception')
        return '6 HTTP 200, chat filtré, stock et sélection reçus, événements du jeu simulés'
    finally:b.close();time.sleep(.35)

def web(m,d):
    tk=m.tk;r=tk.Tk();r.geometry('600x400')
    host=tk.Frame(r);host.pack(fill='both',expand=True);r.update()
    sizes=[];errors=[]
    def fail(*a):errors.append(True);r.quit()
    r.report_callback_exception=fail
    class TestView(m.WikiWebView2):
        layout_script=None
        def navigation_allowed(self,url):return url=='about:blank'
        def navigate(self,url):
            self.call(self.web,6,(ct.c_wchar_p,),'<style>body{margin:0}</style><canvas width="50" height="50"></canvas><script>let ctx=document.querySelector("canvas").getContext("2d");ctx.fillStyle="#127abc";ctx.fillRect(0,0,50,50)</script>')
    def measure():
        v.execute_async(29,'49511172-cc67-4bca-9923-137112f4c4cc','[innerWidth,innerHeight,...document.querySelector("canvas").getContext("2d").getImageData(20,20,1,1).data]',read)
    def read(hr,ptr):
        if hr<0 or not ptr:return fail()
        w,h,*rgb=json.loads(ct.wstring_at(ptr))
        if rgb!=[18,122,188,255] or min(w,h)<50:return fail()
        sizes.append([w,h])
        if len(sizes)==1:r.after(0,change)
        else:r.quit()
    def change():
        v.set_visible(False);r.geometry('900x580');r.update_idletasks();v.set_visible(True);r.after(600,measure)
    def ready(ok,_):
        if not ok:return fail()
        v.set_visible(True);r.after(600,measure)
    v=TestView(r,host,lambda *_:None,lambda:None,fail,lambda *_:None,ready)
    try:
        r.after(25000,fail);v.start(m.wiki_loader_file(d));r.mainloop()
        if errors or len(sizes)!=2 or not all(a<b for a,b in zip(*sizes)):raise RuntimeError('rendu')
        return 'Canvas local et redimensionnement '+str(sizes)
    finally:v.close();r.destroy()

def gpu(m,d,engine,assets):
    q=m.QLocal(d/engine,assets)
    try:
        archive=m.QCUDA if engine=='CUDA' else m.QGPU
        if not all(q.asset(n).is_file() for n in [m.QMODEL,archive]+([m.QRT] if engine=='CUDA' else [])):return 'NON TESTÉ — fichiers LumenAI absents'
        q.launch(q.unpack(archive),q.verify(m.QMODEL),None,engine,threading.Event())
        c,r=q.request('/v1/chat/completions',{'model':'lumen','messages':[{'role':'user','content':'Dis bonjour.'}],'max_tokens':16,'stream':False},60)
        try:data=json.loads(r.read())
        finally:c.close()
        if not data.get('choices') or data.get('usage',{}).get('completion_tokens',0)<=0:raise RuntimeError('inférence')
        return engine+' chargé, couches GPU confirmées par le moteur et génération réussie'
    finally:
        q.close()
        if q.process:
            try:q.process.wait(timeout=5)
            except subprocess.TimeoutExpired:q.process.kill();q.process.wait()
        if getattr(q,'tmp',None):q.tmp.cleanup()

def main():
    report={}
    assets=Path(os.environ.get('LOCALAPPDATA',str(root)))/'WarframeMarketAssistant'/'LumenAI'
    if (root/'LumenAI').is_dir():assets=root/'LumenAI'
    with tempfile.TemporaryDirectory(dir=root,ignore_cleanup_errors=True) as tmp,patch.dict(os.environ,{'LOCALAPPDATA':tmp,'APPDATA':tmp,'HOME':tmp,'USERPROFILE':tmp}):
        m=qa.load_app();d=Path(tmp)
        for name,fn in [('Pont HTTP',bridge),('WebView2',web),('CUDA',gpu),('Vulkan',gpu)]:
            if fn!=bridge and os.name!='nt':report[name]='NON TESTÉ — Windows requis pour ce module'
            elif fn==gpu and '--gpu' not in args:report[name]='NON TESTÉ — option --gpu absente'
            else:
                try:report[name]=fn(m,d,name,assets) if fn==gpu else fn(m,d)
                except Exception as e:report[name]='ÉCHEC — '+type(e).__name__+' '+str(getattr(e,'winerror',''))
            print(name,report[name],flush=True)
            (root/'resultat_local.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf8')
    return int(any(x.startswith('ÉCHEC') for x in report.values()))
if __name__=='__main__':sys.exit(main())
