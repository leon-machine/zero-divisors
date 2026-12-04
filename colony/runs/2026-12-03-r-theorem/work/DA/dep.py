import json,subprocess,sys,re
ids="""angle.imported-singularity-papers-state-selection
hawking.imported-modular-descent-premises-geometric-normalisation
one-relation.imported-single-mode-thermality-modular-period
singularity.chains-state-class-stability
singularity.modular-descent
singularity.modular-flow-boundary-modes-holonomy-universal
singularity.rate-discharge-hypothesis-iii
state-selection.rate-discharge-hypothesis-iii
synthesis.boundary-mode-thermal-entropy
synthesis.quarter-from-temperature
synthesis.residue-from-mode-entropy""".split()
for i in ids:
    d=json.loads(subprocess.run(['python3','colony/labcli.py','get_claim',json.dumps({'id':i})],capture_output=True,text=True).stdout)
    fm=d['front_matter']
    print('\n=====',i,'v',fm.get('version'),fm.get('status'),'|',fm.get('title'))
    for dv in fm.get('derivations',[]) or []:
        print('  uses:',dv.get('uses'),'\n  assumes:',dv.get('assumes'))
    print('  holds_given:',d['derived'].get('holds_given'),'future',d['derived'].get('future_cone_size'))
    print('FORMAL:',d['levels']['formal'][:2500])
    for k,v in (d.get('proofs') or {}).items():
        v=v if isinstance(v,str) else json.dumps(v)
        print('PROOF',k,'len',len(v))
        for m in re.finditer(r'\(R\)|r-regularity-fixed-locus',v):
            s=max(0,m.start()-350); print('   ...',v[s:m.end()+350].replace('\n',' '),'...')
