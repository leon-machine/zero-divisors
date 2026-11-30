import sys, json, subprocess
def show(i, keys=None, maxlen=None):
    out = subprocess.run(['python3','colony/labcli.py','get_claim',json.dumps({'id':i})],capture_output=True,text=True).stdout
    try:
        d = json.loads(out)
    except Exception:
        print(out[:3000]); return
    print('#'*10, i)
    for k,v in d.items():
        if keys and k not in keys: continue
        s = v if isinstance(v,str) else json.dumps(v, ensure_ascii=False)
        if maxlen: s = s[:maxlen]
        print('==',k,':',s)
if __name__=='__main__':
    keys = None
    args = sys.argv[1:]
    if args and args[0].startswith('--keys='):
        keys = args[0][7:].split(','); args = args[1:]
    for a in args: show(a, keys)
