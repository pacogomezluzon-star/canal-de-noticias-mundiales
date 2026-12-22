import commons, time, json, urllib.request, urllib.error, sys, os
def call(fn,*a):
    for att in range(6):
        try: return fn(*a)
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(int(e.headers.get("retry-after","30"))+2)
            else: raise
        except urllib.error.URLError as e:
            print("reintento", e, a[:1], flush=True); time.sleep(5)
def info(title):
    r=commons.api({"action":"query","titles":title,"prop":"imageinfo","iiprop":"url|extmetadata","iiurlwidth":1600})
    p=list(r["query"]["pages"].values())[0]; ii=p["imageinfo"][0]; md=ii.get("extmetadata",{})
    import re; g=lambda k: re.sub("<[^>]+>","",md.get(k,{}).get("value","")).strip()
    return {"title":title,"url":ii.get("thumburl") or ii["url"],"lic":g("LicenseShortName"),"author":g("Artist")[:60]}
def get(url,path):
    url=url.replace("https://thumb.wikimedia.org/","https://upload.wikimedia.org/").split("?")[0]
    req=urllib.request.Request(url,headers=commons.UA)
    data=urllib.request.urlopen(req,timeout=60).read()
    if len(data)<5000: raise urllib.error.URLError("fichero vacio")
    open(path,"wb").write(data)
if __name__=="__main__":
    plan=json.load(open(sys.argv[1])); meta={}
    if os.path.exists("fotos/creditos.json"): meta=json.load(open("fotos/creditos.json"))
    for name,title in plan.items():
        if os.path.exists(f"fotos/{name}.jpg") and os.path.getsize(f"fotos/{name}.jpg")>5000: continue
        i=call(info,"File:"+title); time.sleep(1.5)
        call(get,i["url"],f"fotos/{name}.jpg"); time.sleep(1.5)
        if not os.path.exists(f"fotos/{name}.jpg"): print("FALLO",name,flush=True); continue
        meta[name]=i; print("ok",name,i["lic"],i["author"][:30],flush=True)
        json.dump(meta,open("fotos/creditos.json","w"),ensure_ascii=False,indent=1)
