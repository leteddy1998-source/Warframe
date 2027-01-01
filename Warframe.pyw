"""Premier lancement du ZIP GitHub. Le programme autonome prend ensuite la relève."""
import base64,hashlib,json,os,queue,subprocess,sys,tempfile,threading,tkinter as tk
from tkinter import ttk,messagebox
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FINAL='54aa65c1bb1a724a29a70fb2c55089d3224a1fe48d479872ab6dfb4acdebf1f6'
def assemble(root,report):
    parts=root/'versions'/'15.1.0'
    buf=bytearray()
    for i in range(9):
        buf.extend((parts/f'wma.part{i:02d}').read_bytes());report(i+1)
    raw=(root/'versions'/'15.9.10'/'initial.wma').read_bytes()
    data=json.loads(raw[64:]);out=bytearray()
    for block in data['blocks']:
        if isinstance(block,str):out.extend(base64.b64decode(block,validate=True))
        else:out.extend(buf[block[0]:block[1]])
    if hashlib.sha256(out).hexdigest()!=FINAL:raise ValueError('Fichiers incomplets ou altérés. Extrais de nouveau le ZIP.')
    report(10)
    return out
def main():
    w=tk.Tk();w.title('Warframe Market Assistant');w.configure(bg='#0B111B')
    label=tk.Label(w,text='Préparation de WMA 15.5',font=('Segoe UI',14,'bold'),bg='#0B111B',fg='#66DECB')
    label.pack(padx=30,pady=16)
    bar=ttk.Progressbar(w,length=360,maximum=10);bar.pack(padx=22,pady=(0,22))
    events=queue.Queue();target=Path(__file__).resolve();initial=target.read_bytes()
    def work():
        try:
            out=assemble(ROOT,events.put)
            with tempfile.NamedTemporaryFile(dir=ROOT,delete=False) as t:
                t.write(out);name=Path(t.name)
            try:
                if target.read_bytes()!=initial:raise ValueError('Un autre lancement a modifié le programme.')
                os.replace(name,target)
            finally:name.unlink(missing_ok=True)
            events.put('ready')
        except Exception as e:events.put(e)
    def tick():
        try:value=events.get_nowait()
        except queue.Empty:w.after(50,tick);return
        if isinstance(value,Exception):messagebox.showerror('Préparation',str(value),parent=w);w.destroy();return
        if value=='ready':
            try:subprocess.Popen([sys.executable,str(target)],creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            except OSError:messagebox.showinfo('Prêt','Rouvre Warframe.pyw pour terminer.',parent=w)
            w.destroy();return
        bar.configure(value=value);label.config(text='Préparation de WMA · '+str(value*10)+' %');w.after(45,tick)
    w.protocol('WM_DELETE_WINDOW',w.withdraw)
    threading.Thread(target=work,daemon=True).start();tick();w.mainloop()
if __name__=='__main__':main()
