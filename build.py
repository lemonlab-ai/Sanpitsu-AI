from pathlib import Path
import base64
import json

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / 'assets' / 'wen'


def build():
    script = (ASSETS / 'glyphs.js').read_text('utf8')
    prefix, data = script.split('const D = ', 1)
    records = json.loads(data.strip().removesuffix(';'))
    columns = (ASSETS / 'columns.txt').read_text('utf-8-sig').split()
    expected = [(c, i, j) for i, line in enumerate(columns) for j, c in enumerate(line)]
    assert len(records) == 294
    assert [(a['c'], a['col'], a['row']) for a in records] == expected
    for i, record in enumerate(records, 1):
        assert record['paths'] and all(d.startswith('M') and d.endswith('Z') for d in record['paths'])
        assert len(record['pics']) == 3
        for j, variant in enumerate(('original', 'ink', 'slim')):
            file = ASSETS / variant / f'{i:03}.webp'
            assert file.relative_to(ROOT).as_posix() == record['pics'][j]
            raw = file.read_bytes()
            assert raw[:4] == b'RIFF' and raw[8:12] == b'WEBP'
            record['pics'][j] = 'data:image/webp;base64,' + base64.b64encode(raw).decode()
    page = (ROOT / 'index.html').read_text('utf8')
    scripts = {
        '<link rel="stylesheet" href="reader.css" />': ('style', (ROOT / 'reader.css').read_text('utf8')),
        '<script src="assets/wen/glyphs.js"></script>': ('script', prefix + 'const D = ' + json.dumps(records, ensure_ascii=False) + ';'),
        '<script src="reader.js"></script>': ('script', (ROOT / 'reader.js').read_text('utf8')),
    }
    for tag, (element, content) in scripts.items():
        assert page.count(tag) == 1, tag
        page = page.replace(tag, f'<{element}>\n{content}\n</{element}>')
    out = ROOT / 'dist' / 'sanpitsu.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, 'utf8')
    print(f'{len(records)} glyphs, {sum(len(a["paths"]) for a in records)} paths -> {out}')


if __name__ == '__main__':
    build()
