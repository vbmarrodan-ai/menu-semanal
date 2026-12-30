import re, sys
sys.path.insert(0,'.')
import recetas_a, recetas_b, recetas_c, recetas_d
from recetas_a import R
UNIT_WORDS = ['g','kg','ml','l','diente','cda','cdta','lata','pizca','manojo','rama','hoja','hebra','loncha','rebanada','placa','lámina','oblea','cabeza','trozo','filete','barra','mazorca']
def num(s):
    if '/' in s: a,b=s.split('/'); return float(a)/float(b)
    return float(s.replace(',','.'))
def parse_ing(line):
    line=line.strip()
    m=re.match(r'^(\d+(?:[.,]\d+)?|\d+/\d+)\s+(.*)$',line)
    if not m: return [None,'',line]
    q=num(m.group(1)); rest=m.group(2)
    w=rest.split(' ',1)
    if w[0] in UNIT_WORDS and len(w)>1: return [q,w[0],w[1]]
    return [q,'ud',rest]
def parse_steps(s):
    out=[]
    for line in s.strip().split('\n'):
        t,mn=line.rsplit('|',1); out.append([t.strip(),int(mn)])
    return out
