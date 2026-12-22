import subprocess,os,re,json,sys
os.chdir(sys.argv[1])
lines=[l.strip() for l in open('texto.txt') if l.strip()]
P=os.environ.get('HTTPS_PROXY'); os.makedirs('partes',exist_ok=True)
words=[];t=0.0;files=[]
ts=lambda s:(lambda h,m,x:int(h)*3600+int(m)*60+float(x.replace(',','.')))(*s.split(':'))
for i,l in enumerate(lines):
    mp=f'partes/p{i}.mp3'; vt=f'partes/p{i}.vtt'; d=0;got="";cues=[]
    for a in range(10):
        subprocess.run(['edge-tts','--proxy',P,'--voice','en-US-BrianMultilingualNeural','--rate=+5%','--text',l,'--write-media',mp,'--write-subtitles',vt],capture_output=True,timeout=90)
        try:
            d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp],stderr=subprocess.DEVNULL).strip())
            cues=re.findall(r'(\d\d:\d\d:\d\d,\d+) --> (\d\d:\d\d:\d\d,\d+)\n(.+?)\n',open(vt).read())
            got=" ".join(c[2] for c in cues)
            if d>1 and len(got.split())>=len(l.split())-1: break
        except Exception: pass
    print(i,round(d,2),len(l.split()),len(got.split()),flush=True)
    for a_,b_,txt in cues:
        a_,b_=ts(a_),ts(b_); ws=txt.split(); L=sum(len(w)+1 for w in ws); t0=a_
        for w in ws:
            dd=(b_-a_)*(len(w)+1)/L; words.append({"text":w,"type":"word","start":round(t+t0,3),"end":round(t+t0+dd*0.9,3)}); t0+=dd
    files.append(mp); t+=d+0.25
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t','0.25','-c:a','libmp3lame','-b:a','48k','partes/sil.mp3'])
open('partes/lista.txt','w').write("".join(f"file '{os.path.abspath(f)}'\nfile '{os.path.abspath('partes/sil.mp3')}'\n" for f in files))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','partes/lista.txt','-c:a','libmp3lame','-b:a','128k','voz.mp3'])
json.dump({"words":words},open('palabras.json','w'),ensure_ascii=False)
print("FIN",[(w['text'],w['start']) for w in words if w['text'].rstrip('.') in ('Uno','Dos','Tres','Cuatro','Cinco')])
