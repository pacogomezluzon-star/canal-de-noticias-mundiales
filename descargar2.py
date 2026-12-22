import commons, json, os, re, time, hashlib, urllib.request, urllib.parse, urllib.error
plan=json.load(open("fotos/plan.json"))
cred=json.load(open("fotos/creditos.json")) if os.path.exists("fotos/creditos.json") else {}
todo={k:v for k,v in plan.items() if not (os.path.exists(f"fotos/{k}.jpg") and os.path.getsize(f"fotos/{k}.jpg")>5000)}
# 1 sola petición de metadatos para todas
for att in range(8):
    try:
        r=commons.api({"action":"query","titles":"|".join("File:"+t for t in todo.values()),"prop":"imageinfo","iiprop":"extmetadata"}); break
    except urllib.error.HTTPError as e:
        w=int(e.headers.get("retry-after","30"))+2; print("429 api, espera",w,flush=True); time.sleep(w)
norm={n["to"]:n["from"] for n in r["query"].get("normalized",[])}
g=lambda md,k: re.sub("<[^>]+>","",md.get(k,{}).get("value","")).strip()
bytitle={}
for p in r["query"]["pages"].values():
    md=p["imageinfo"][0].get("extmetadata",{}); bytitle[p["title"]]={"lic":g(md,"LicenseShortName"),"author":g(md,"Artist")[:60]}
for k,t in todo.items():
    name=t.replace(" ","_"); h=hashlib.md5(name.encode()).hexdigest()
    q=urllib.parse.quote(name)
    urls=[f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/1920px-{q}",
          f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"]
    url=urls.pop(0)
    for att in range(10):
        try:
            data=urllib.request.urlopen(urllib.request.Request(url,headers=commons.UA),timeout=60).read()
            if len(data)>5000: open(f"fotos/{k}.jpg","wb").write(data); break
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(int(e.headers.get("retry-after","20"))+2)
            elif urls: url=urls.pop(0)
            else: print("HTTP",e.code,k,flush=True); break
        except urllib.error.URLError as e: time.sleep(5)
    meta=bytitle.get("File:"+t) or next((v for kk,v in bytitle.items() if kk.replace("_"," ")==("File:"+t).replace("_"," ")),{})
    if os.path.exists(f"fotos/{k}.jpg"):
        cred[k]={"title":t,**meta}; print("ok",k,meta.get("lic"),flush=True)
        json.dump(cred,open("fotos/creditos.json","w"),ensure_ascii=False,indent=1)
    else: print("FALLO",k,flush=True)
    time.sleep(1)
print("FIN")
