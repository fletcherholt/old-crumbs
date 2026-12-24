from pathlib import Path

from assets import build

VERSION = '2.2.1'
ROOT = Path(__file__).resolve().parent.parent
HEADER = f'''/* ==UserStyle==
@name           Old Crumbs
@namespace      crumbs.wtf
@version        {VERSION}
@description    Dark old-web theme for Crumbs
@author         Fletcher Holt
@license        MIT
==/UserStyle== */'''

images, glyphs, _ = build('#30251c', ['#30251c', '#30251c', '#433427', '#574433'], ['#5d4938', '#6f5843', '#4a3a2d'])
css = (ROOT / 'src/theme.src.css').read_text()
for name, uri in images.items():
    assert f'@@{name}@@' in css, name
    css = css.replace(f'@@{name}@@', uri)
assert '@@' not in css and css.count('{') == css.count('}')

inner = '\n'.join('  ' + line if line else line for line in css.rstrip('\n').split('\n'))
(ROOT / 'old-crumbs.css').write_text(css)
(ROOT / 'old-crumbs-hosted.css').write_text('@import url("https://crumbs.wtf/static/styles/crumbs/style.css");\n\n' + css)
(ROOT / 'old-crumbs.user.css').write_text(HEADER + '\n\n@-moz-document domain("crumbs.wtf") {\n' + inner + '\n}\n')
print(glyphs, 'glyphs,', len(css) // 1024, 'KB')
