"""mkpage.py BUNDLE BASE OUT : the app page (BASE) with its code script (the one beginning (()=>{var) replaced by BUNDLE"""
import sys
bundle, base, out = sys.argv[1:4]
s = open(base, encoding='utf-8').read(); js = open(bundle, encoding='utf-8').read().replace('</script', '<\\/script')
k = s.find('<script>(()=>{var')
if k < 0:
    k = s.find('(()=>{var') - len('<script>')
assert s[k:k + 8] == '<script>', s[k:k + 40]
e = s.find('</script>', k)
s2 = s[:k + 8] + js + s[e:]
open(out, 'w', encoding='utf-8').write(s2); print('page', len(s2), 'chars; code', len(js))
