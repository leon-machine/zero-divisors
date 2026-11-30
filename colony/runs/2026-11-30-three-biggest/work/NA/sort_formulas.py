#!/usr/bin/env python3
"""Fourth pass: sort every formula of formulas.json that carries a cosmological class (LAMBDA, H, N, COUNT)
into the classes used by the result. Rules are regular expressions, applied in order; what no rule takes is
printed as UNSORTED and must be given a class by hand in MANUAL below. Output: formulas_sorted.md.

Classes
  T    a monomial relation of the result's table, or a rewriting or a definition feeding one
  D    a relation with a sum: rung locus and vacuum (N*, m, lambda, eta), mass-weight dictionary and Casimir
       value (nu, w, Delta), the join m^2 = 2|B|^2 + (Lambda/3) C with free composite data
  E    the field equation or a consequence with a free source or free matter data (T, rho, tau)
  P    a formula in Lambda or H alone with chart data (I_Lambda, sigma, W, x) or a free solution parameter
       (a hole's mass M, a radius r, a Kasner time tau): homogeneous under the rescaling with lengths ~ 1/s
  R    a record value or an inequality between record values
  X    not carried to itself by the rescaling: stored as excluded, failed or conditional (clause (iv), (v))
  O    not a scale relation: the letters stand for something else (Hermitian norm, cohomology, a group, a
       projector, a cut-off, a confinement scale, a coupling tensor)
The rules are heuristic. The boundaries between P, E, O and R are not sharp and a few formulas sit in a
neighbouring class (Kasner rates H_i under O, loop vertex functions under P); none of that bears on the
result, which needs two things of this file: that class X is complete (assigned by hand, from reading every
formula of classes T, D, R and X and the sentences of relations_candidates.md around them), and that T and D
contain no relation outside the result's table and its clause (iii).
Usage: python3 sort_formulas.py"""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from symbols import CLASSES
COMP = {k: [re.compile(p) for p in v] for k, v in CLASSES.items()}
def cls(s): return {k for k, ps in COMP.items() if any(p.search(s) for p in ps)}
d = json.load(open(os.path.join(HERE, 'formulas.json')))

X_IDS = {  # (entity, substring) -> X
    ('synthesis.majorana-scale-not-carried-by-rung-frame-boost', 'M^{2} = \\kappa^{2}'),
    ('families.absolute-scale-clean-negative-result', 'm_{h} \\sim'),
    ('families.why-kinematic-attacks-had-fail', 'm_{h}'),
    ('families.why-kinematic-attacks-had-fail', 'N^{a - 1}'),
    ('synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall', 'H^{2} = \\bar{M}_{P}^{2}/(2\\alpha)'),
    ('synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall', 'H^{2} < \\bar{M}_{P}^{2}/(4\\alpha)'),
    ('synthesis.promoted-norm-one-global-pair', '\\Lambda_{\\max}'),
    ('standard-model.one-vev-vector-relations-breaking-pattern', 'm_{u}m_{d}'),
    ('standard-model.lifted-components-read-vevs', 'm_{\\nu} = m_{u}'),
}
RULES = [
 ('O', r'\[q\(M\)|q\(M\)|\\sigma_\{[12]\}\(N\)|w_?\{?1?\}?\(N\)|H\^\{[0-9*k r+-]+\}\(|\\pi_\{[0-9]\}\(G/H\)|G/H|G = SU|H \\to G|\\mathrm\{WF\}|\\Lambda\^\{\\mathsf|\\Lambda\^\{?2\}?_\{abcd|\\bar\{\\Lambda\}|\\Lambda\[x\]|V_\{\\Lambda\}|\\Lambda\\Psi|\\Lambda\\Phi|\\Lambda k|\\Lambda\s*=\s*\\tfrac12 nk|\\Lambda\\,p|\\Lambda p|\\psi_\{\\mathcal\{H\}\}|H_\{0\}\\gamma|H_\{[012]\}|\\mathbb\{V\}|\\omega\(x\) = \\langle h\(N\)|\\Lambda_\{5\}|\\operatorname\{div\}|\\bar\\Lambda|\\Lambda\^\{\\mu\}|h\(N\)|\\shL|T_\\Lambda|H = H_\{0\} - GXX|\\Lambda = M_\{P\}|\\Lambda\^\{2\} = |\\Lambda \\ge 10|0 \\leq \\lambda \\leq \\Lambda|\\lambda = \\Lambda\}|\\Big\|_\{\\Lambda\}|0 < \\lambda < \\Lambda|\\int_\{0\}\^\{\\Lambda\}|\\Lambda = P,T|\\gamma_\{0\}\\tilde|\\gamma_\{0\}\\cdot\\Lambda|\\Lambda\[\(DU\)|m_\{r\} = c_\{r\}|m = c\\Lambda|D\(R\\,\\psi|\\Lambda\^\{\\mathsf T\}|H_i|H\^\{2\} = 3$|H\^\{2\} = \\tfrac17|H = H_\{0\}\^\{\(j\)|N\(\\rho\)|N \\le 1/\\kappa|N_\{h\}|N_\{c\}|N = A/|N\\ln 2|N_\{\\mathrm\{6a\}\}|N_\{\\mathrm\{epoch\}\}|N\\langle s'),
 ('R', r'\\approx|\\times\s*10\^|10\^\{|H_\{?0\}?|\\Omega_\{\\Lambda\}|\\Omega_\{m\}|= 67|= 70|A_\{s\}|T_\{d\}|T_\{\\max\}|M_\{H\}|k_\{\*\}|2\^\{40[78]\}|2\^\{39[89]\}|2\^\{2\^'),
 ('T', r'N\s*:?=\s*M_\{?P\}?\s*/\s*H|N\s*=\s*M_\{?P\}?\\sqrt|N\^\{?2\}?\s*=\s*M_\{P\}\^\{2\}/Q|G\\Lambda\s*=\s*3|G\\Lambda N\^|N\^\{2\}\s*=\s*3/\(G|N\^\{2\} = \\ell|H/M_\{P\}\)\^\{2\}|G\s*=\s*M_\{P\}\^\{-2\}|S_\{\\Lambda\}|A_\{\\Lambda\}|\|J\||\\pi N\^|N\^\{2\}/\\ln|C = \|J\||Gv\^\{2\}N|v/H\s*=|v/M_\{P\}\s*=\s*\(v/H\)|\(v/M_\{P\}\)\^\{2\}|\(m/M_\{P\}\)\^\{2\}N|\(\\mu/M_\{P\}\)|m/M_\{P\}\)\\,N|= N \\cdot|N\\,\(m/M|x = m/H|m/M_\{P\} = \\sqrt|N_\{w\}|\\kappa_\{?c\}?|\\kappa_\{\\Lambda\}|T_\{\\Lambda\}|\\beta\s*=\s*2\\pi/H|\\beta \;=|p \;=|\\rho\^\{2\}\s*=\s*12|\\rho_\{\\Lambda\}|\\Lambda\\rho\^\{2\}|\\Lambda = 12/\\rho|\\ell\^\{?2\}?\s*=|\\ell\s*=|R_\{h\}|\\alpha\s*=\s*-\\?f?r?a?c?\{?3|\\alpha = -3|2\\pi\\alpha\\chi|S\[\\Sigma\]|S_\{E\}\[P\]|S\'\[P\]|A\(P\)|3\\pi/\\Lambda|I_\{\\mathrm\{EH\}\}|I_\{\\mathrm\{MM\}\}|\\ell\^\{2\}/\(64|k = 1/\(64|\|\\alpha\| = 16|\|a\|\\,N\^\{2\}|T\^\{\\Lambda\}|\\rho = \\Lambda/8|\\Lambda/8\\pi G = \\rho|8\\pi G\\rho = \\Lambda|P_\{\\Phi\}|T = H_\{\\Lambda\}|d\(N\^\{?2\}?\)/d\\Lambda|\\exp\(S|Q\(I\S*\)\s*=|\\Lambda\s*:?=\s*3|H\^\{?2\}?\s*:?=\s*\\Lambda/3|H\^2 = Q|H = \\sqrt\{\\Lambda|H = \(\\Lambda|\\Lambda\s*:?=\s*6\\rho|\\rho = \\Lambda/6|\\Lambda = 6|H\^\{2\} = Q|\\kappa\^\{2\} = \\Lambda|r = 1/H|\\ell = 1/H|\\lambda = \\Lambda/6|\\lambda = H\^\{2\}/2|2\\lambda = \\Lambda|\\lambda = \\Lambda/3|\\LH|d\\Lambda = 0|d = \\Lambda/3|f\(N/\\kappa\)|\\mathrm\{Im\}\\,w = f|\\Lambda \\to|H \\to sH|G \\to G|N = 10'),
 ('D', r'\\mathsf\{N\}|m\^\{?\*|\\lambda_\{H\}|\\eta = \\log|\\alpha = \(H|\|\\alpha\||\\alpha\\beta|Q\(c|Q = -H|L = \\{|L_\{H\}|c_\{\\lambda\}|c_\{\\mu\}|\\mu \\mapsto|\\lambda\^\{2\}|H\^\{2\}/\\lambda|\\sinh|\\cosh|\\tan\\beta|M_\{[du]\} =|\\xi G|K = H\^\{4\}|N_\{1\}N_\{2\}|G_\{-r\}|dQ = |r = \\lambda|\\\|B_\{s\}|V = a|V\(c|K_\{\+\}|V_\{D\}|\\nu|w\(w|\\Delta|c\(w|\\operatorname\{Im\}\s*w|\\mathrm\{Im\}\\,w|B_\{\\Lambda\}|B\^\{il\}|\|B|m\^\{2\}|\\hat\{?m\}?\^\{2\}|m = \\sqrt|C_\{2\}|\\beta_\{k\}|\\tr\s*M|\\sum_\{k\}|P = M\(I|P_\{\\Lambda\}|Q\(P\)|\\hat\{C\}|\\ip\{\\hat|H\^\{2\} = M\^\{2\}|\\kappa = -m|\\delta b|c = \\tfrac\{\\Lambda\}\{3\}v|c = v_\{4\}|\\nO\' \+|X\(I\)|Q\(dc|l = \\sqrt\{6|l/\\LH'),
 ('E', r'\\mathcal\{G\}|G_\{ab\}|\\Ric|R_\{ab\}|T\(|T_\{ab\}|\\tau|\\rho_\{m\}|\\tilde\\rho|\\tilde p|\\ddot|\\dot a|G_\{\\mathrm\{cl\}\}|G_\{e\}|\\eta = |\\eta/c|8\\pi G|4\\pi G|\\Sch|\\mathcal\{R\}|\\mathcal\{L\}|L_\{f\}|\\mathcal\{E\}|C/a|T_\{A\}|x = 2\\alpha|\\rho = C|\\psi|a_\{1\}\^\{2\}|a_\{2\} =|s = 8|\\nabla|\\Box|H\^\{2\} = \\tfrac13|H\^\{2\} = \\frac|H\^\{2\} = \\tfrac16|\\Lambda = 3u|\\Lambda\\,\(\\tilde|\\Lambda = \\tilde|\\Lambda := R/4|\\Lambda = \\lambda/\\alpha|\\Lambda = b/a|\\Lambda\' = |\\Lambda = c_\{2\}|\\Lambda_\{J\}|\\Lambda_\{\\mathrm\{eff\}\}|\\omega_v|\\omega_\{\\ell|E - \\tfrac83|\(3k/\\Lambda|R = 4\\Lambda|J/4|J = 2\\Lambda|P_\{ab\}|P = \(\\Lambda|\\sigma_2|m\^\{2\}/H\^\{2\} = 12'),
 ('P', r'.'),
]
MANUAL = {}
rows = []
for eid, r in sorted(d.items()):
    for f in r['formulas']:
        c = cls('$' + f + '$')
        if not (c & {'LAMBDA', 'H', 'N', 'COUNT'}):
            continue
        lab = None
        for (xe, sub) in X_IDS:
            if xe == eid and sub in f:
                lab = 'X'
        if lab is None:
            lab = MANUAL.get((eid, f))
        if lab is None:
            if re.search(RULES[1][1], f) and not re.search(r'\\gamma_|SU\(|\\pi_\{[0-9]|H_\{0\}\^\{\(j|H_\{[12]\}|H_0 \\perp|\\Sig', f):
                lab = 'R'                       # record values first, unless the H_0 is a metric function or a group
        if lab is None:
            for L, pat in RULES:
                if re.search(pat, f):
                    lab = L; break
        rows.append((lab, eid, r['status'], f))
cnt = collections.Counter(x[0] for x in rows)
with open(os.path.join(HERE, 'formulas_sorted.md'), 'w') as out:
    out.write('# Every formula with a cosmological symbol class at formal level, sorted\n\n')
    out.write('Generated by sort_formulas.py from formulas.json (rules in the script; class X by entity and text).\n')
    out.write('Counts: ' + ', '.join('%s %d' % kv for kv in sorted(cnt.items())) + '; total %d in %d entities.\n\n' % (len(rows), len({x[1] for x in rows})))
    for L in 'XTDERPO':
        sel = [x for x in rows if x[0] == L]
        out.write('## Class %s (%d)\n\n' % (L, len(sel)))
        for _, eid, st, f in sel:
            out.write('- %s [%s]: $%s$\n' % (eid, st, f[:300]))
        out.write('\n')
print(cnt, len(rows), len({x[1] for x in rows}))
