import sys, json, asyncio, os
sys.path.insert(0,'/workspace/capcot_main/scripts'); sys.path.insert(0,'/workspace/work_tanda2')
import montar_capsula as M
from split import sentences, group
from concurrent.futures import ProcessPoolExecutor
def medir(args):
    n,text=args
    gs=group(sentences(text)); tot=0
    for i,p in enumerate(gs):
        mp=f'/tmp/m2_{n}_{i}.mp3'
        asyncio.run(M.tts(p,'es-MX-JorgeNeural',mp,'+7%','-2Hz'))
        tot+=M.dur(mp)+0.6
    return n,tot,sum(len(g.split()) for g in gs)
if __name__=="__main__":
    G={int(k):v for k,v in json.load(open(sys.argv[1])).items()}
    sel=[int(x) for x in sys.argv[2:]] or sorted(G)
    with ProcessPoolExecutor(6) as ex:
        for n,t,w in ex.map(medir,[(n,G[n]) for n in sel]):
            print(f"{n:2d} palabras {w:3d} voz+pad {t:5.1f}  total {t+6:5.1f}",flush=True)
