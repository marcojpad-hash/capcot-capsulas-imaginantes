import sys, json, urllib.request, urllib.parse, re
UA={'User-Agent':'CAPCOT-capsulas/1.0 (marcosabines@gmail.com)'}
def api(**p):
    p['format']='json'
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA)))
def search(q,n=15):
    r=api(action='query',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='extmetadata|size|mime',iiextmetadatafilter='LicenseShortName|Artist|ImageDescription')
    out=[]
    for p in (r.get('query',{}).get('pages',{}) or {}).values():
        ii=p['imageinfo'][0]; m=ii['extmetadata']
        if not ii['mime'].startswith('image/'): continue
        out.append((p['title'],ii['width'],ii['height'],m.get('LicenseShortName',{}).get('value'),re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:40]))
    return out
if __name__=='__main__':
    for q in sys.argv[1:]:
        print('##',q)
        for o in search(q): print(' ',o)
