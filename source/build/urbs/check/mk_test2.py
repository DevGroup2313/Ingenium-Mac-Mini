# make test2/index.html from web/index.html and dist/urbs_ao.js, as pack_urbs.py's files mode does (test2/data is kept)
import os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(R, 'web', 'index.html'), encoding='utf-8').read()
js = open(os.path.join(R, 'web', 'dist', sys.argv[1] if len(sys.argv) > 1 else 'urbs_ao.js'), encoding='utf-8').read()
tag = '<script type="module" src="src/urbs.js"></script>'
assert html.count(tag) == 1 and '</script' not in js.lower()
page = html.replace('<!--DATA-->', '').replace('<!--HEAD-->', '')
page = page.replace(tag, '<script>\n' + js + '\n</script>')
open(os.path.join(R, 'test2', 'index.html'), 'w', encoding='utf-8').write(page)
print('test2/index.html', len(page))
