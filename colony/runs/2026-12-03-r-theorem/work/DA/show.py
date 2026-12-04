import json,subprocess,sys
def show(i,proof=False,maxc=6000):
    out=subprocess.run(['python3','colony/labcli.py','get_claim',json.dumps({'id':i})],capture_output=True,text=True).stdout
    try: d=json.loads(out)
    except Exception: print(out[:2000]); return
    fm=d.get('front_matter',{})
    print('=====',i,'v',fm.get('version'),fm.get('status'),'|',fm.get('title'))
    for dv in fm.get('derivations',[]) or []:
        print('  uses:',dv.get('uses'),'assumes:',dv.get('assumes'))
    print('  holds_given:',d.get('derived',{}).get('holds_given'))
    print('FORMAL:',d.get('levels',{}).get('formal','')[:maxc])
    if proof:
        for k,v in (d.get('proofs') or {}).items():
            print('PROOF',k,':',(v if isinstance(v,str) else json.dumps(v))[:maxc])
if __name__=='__main__':
    proof='-p' in sys.argv
    mc=6000
    for a in sys.argv[1:]:
        if a.startswith('-m'): mc=int(a[2:])
    for a in sys.argv[1:]:
        if not a.startswith('-'): show(a,proof,mc)
