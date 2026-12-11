# -*- coding: utf-8 -*-
import io, re, sys
sys.path.insert(0, '.')
from trad_lote1 import TRAD1
from trad_lote2 import TRAD2
from trad_lote3 import TRAD3
TRAD = {}
TRAD.update(TRAD1); TRAD.update(TRAD2); TRAD.update(TRAD3)
p = 'res/values-pt/strings.xml'
raw = io.open(p, encoding='utf-8').read()
count = 0
def esc(s):
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace("'", "\'")
for k, v in TRAD.items():
    pat = re.compile(r'(<string name="' + re.escape(k) + r'"[^>]*>)(.*?)(</string>)', re.S)
    m = pat.search(raw)
    if m:
        inner = m.group(2).strip()
        q = inner.startswith('"')
        newv = esc(v)
        raw = raw[:m.start(2)] + ('"%s"' % newv if q else newv) + raw[m.end(2):]
        count += 1
    else:
        print('NAO ENCONTRADO:', k)
io.open(p, 'w', encoding='utf-8').write(raw)
print('aplicadas:', count, 'de', len(TRAD))
