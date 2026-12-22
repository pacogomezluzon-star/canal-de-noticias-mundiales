import json, sys, urllib.request, urllib.parse, re
UA = {"User-Agent": "MinutoMundiNewsBot/1.0 (https://www.instagram.com/minuto.mundi/) python-urllib"}
def api(params):
    params.update({"format": "json"})
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
def search(q, n=6):
    r = api({"action": "query", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6, "gsrlimit": n,
             "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 1600})
    out = []
    for p in (r.get("query", {}).get("pages", {}) or {}).values():
        ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
        g = lambda k: re.sub("<[^>]+>", "", md.get(k, {}).get("value", ""))[:80]
        out.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii.get("thumburl"),
                    "lic": g("LicenseShortName"), "author": g("Artist"), "date": g("DateTimeOriginal")[:10]})
    return out
if __name__ == "__main__":
    for q in sys.argv[1:]:
        print("##", q)
        for x in search(q): print(" ", x["title"][5:70], x["w"], "x", x["h"], "|", x["lic"], "|", x["author"][:30], "|", x["date"])
