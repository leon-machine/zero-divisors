import sys, json, subprocess
def show(i, levels=('formal',), maxlen=12000):
    out = subprocess.run(['python3','colony/labcli.py','get_claim',json.dumps({'id':i})],capture_output=True,text=True).stdout
    d = json.loads(out)
    fm = d.get('front_matter',{})
    print('#'*10, i, 'v', fm.get('version'), fm.get('status'), '|', fm.get('title'))
    for dv in fm.get('derivations',[]):
        print('  uses:', dv.get('uses'), 'assumes:', dv.get('assumes'))
    lv = d.get('levels',{})
    for l in levels:
        print('--',l,':', (lv.get(l) or '')[:maxlen])
if __name__=='__main__':
    args=sys.argv[1:]; levels=('formal',); maxlen=12000
    while args and args[0].startswith('--'):
        a=args.pop(0)
        if a.startswith('--levels='): levels=a[9:].split(',')
        if a.startswith('--max='): maxlen=int(a[6:])
    for a in args: show(a, levels, maxlen)
