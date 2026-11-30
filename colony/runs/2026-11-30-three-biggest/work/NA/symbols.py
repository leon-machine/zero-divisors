"""Symbol classes of the audit (regular expressions on the LaTeX source); shared by audit.py and
relations_extract.py."""
CLASSES = {
    'LAMBDA': [
        # \Lambda followed by something that is not an exterior power, a subscripted confinement scale,
        # or a module letter; I_\Lambda, S_\Lambda, A_\Lambda and R_\Lambda count.
        r'\\Lambda(?!\^\{?\\bullet)(?!\^\{?[0-9kpqrjn+\-])(?!\^\{\\mathrm\{(?:even|odd|top))(?!_\{?(?:\\mathrm\{)?(?:QCD|2|6|c|\\chi|\\text|IR|UV|\d))(?!\s*[WVUF]\b)(?!\^\{\\pm)(?!\^\{\*)(?!\()',
        r'cosmological constant', r'cosmological-constant', r'dark energy', r'de Sitter rate',
        r'de Sitter (?:radius|sphere|ball|length|scale|horizon)', r'\\LH(?![A-Za-z])', r'\\ell\^\{?2\}?\s*=\s*\\tfrac\{3\}|\\ell\^\{?2\}?\s*=\s*3/', r'\\ell\s*=\s*\\sqrt\{\\?(?:frac|tfrac)?\{?3',
        r'cosmological horizon', r'R_\{?h\}?', r'\\kappa_\{\\Lambda\}',
    ],
    'H': [
        r'Hubble', r'/H(?![A-Za-z_])', r'(?<![A-Za-z\\_{])H\^\{?-?[24]\}?', r'H_\{?0\}?', r'H\^\{-1\}',
        r'\\pi/H', r'H\s*=\s*M_', r'H_\{\\Lambda\}', r'(?<![A-Za-z\\])H\s*[<>]\s*0', r'\bsH\b',
        r'H\'\^\{?2',
    ],
    'G': [
        r"Newton's constant", r'Newton constant', r'G_\{?N\}?', r'G\\Lambda', r'\\Lambda\s*G', r'\\xi\s*G',
        r'\\pi\s*G(?![A-Za-z])', r'/\(?4\s*G\)?', r'G\s*=\s*M_', r'Gv\^', r'G\\rho', r'G\\hbar', r'G\s*H\^',
        r'GM(?![A-Za-z])', r'\bG\s*\\to\b', r'/G(?![A-Za-z_(])', r'2G(?![A-Za-z_])',
        r'gravitational constant', r'G\^\{-1\}', r'\\kappa_\{?c\}?',
    ],
    'MP': [r'M_\{?P\}?', r'\\bar\{?M\}?_\{?P', r'M_\{\\mathrm\{P', r'Planck', r'\\ell_\{?P'],
    'N': [
        r'N\s*=\s*M_\{?P\}?\s*/\s*H', r'M_\{?P\}?\s*/\s*H', r'N\^\{-[24]\}', r'\\pi\s*N\^', r'N\^\{?2\}?\s*/\s*\\ln',
        r'10\^\{-?6[01]\}', r'10\^\{-?12[0-3]\}', r'the number \$N\$', r'large number', r'\(N\)',
        r'the-number-n', r'value of \$N\$', r'\$N\$ is (?:free|large|initial|a parameter)', r'Dirac coincidence',
        r'v/H', r'3N\^\{-2\}',
    ],
    'COUNT': [
        r'\|J\|', r'horizon count', r'horizon entropy', r'horizon mode', r"horizon's mode", r'mode count',
        r'S_\{\\Lambda\}', r'A_\{\\Lambda\}', r'Gibbons', r'de Sitter entropy', r'boundary mode space',
        r'4\s*\\ln\s*2', r'\\ln 2', r'area law', r'Bekenstein',
    ],
}
