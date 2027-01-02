from pathlib import Path
import base64
import json
import argparse
import shutil
from tempfile import TemporaryDirectory

def publish(source, dest):
    dest.parent.mkdir(exist_ok=True, parents=True)
    dest.write_bytes(source.read_bytes())


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / 'assets'


def embed(edition, name, count, web, offline):
    folder = ASSETS / edition
    declaration = f'const {name} = '

    script = (folder / 'glyphs.js').read_text('utf8')
    publish(folder/'glyphs.js', web/'assets'/edition/'glyphs.js')
    prefix, data = script.split(declaration, 1)
    records = json.loads(data.strip().removesuffix(';'))
    columns = (folder / 'columns.txt').read_text('utf-8-sig').splitlines()
    expected = [(c, i, j) for i, line in enumerate(columns) for j, c in enumerate(line) if c != ' ']
    assert len(records) == count
    assert [(a['c'], a['col'], a['row']) for a in records] == expected
    for i, record in enumerate(records, 1):
        assert record['paths'] and all(d.startswith('M') and d.endswith('Z') for d in record['paths'])
        assert len(record['pics']) == 3
        for j, variant in enumerate(('original', 'ink', 'slim')):
            file = folder / variant / f'{i:03}.webp'
            assert file.relative_to(ROOT).as_posix() == record['pics'][j]
            raw = file.read_bytes()
            assert raw[:4] == b'RIFF' and raw[8:12] == b'WEBP'
            publish(file, web/file.relative_to(ROOT))
            if offline:
                record['pics'][j] = 'data:image/webp;base64,' + base64.b64encode(raw).decode()
    print(edition, len(records), 'glyphs')
    if not offline:
        return ''
    return prefix + declaration + json.dumps(records, ensure_ascii=False) + ';'


def build(web, offline):
    for name in ('index.html', 'reader.js', 'reader.css', 'LICENSE'):
        publish(ROOT/name, web/name)
    for name in ('COPYING', 'english.txt', 'zh_TW.UTF-8.txt'):
        publish(ASSETS/'wen'/name, web/'assets'/'wen'/name)
    page = (ROOT / 'index.html').read_text('utf8')
    scripts = {
        '<link rel="stylesheet" href="reader.css" />': ('style', (ROOT / 'reader.css').read_text('utf8')),
        '<script src="reader.js"></script>': ('script', (ROOT / 'reader.js').read_text('utf8')),
    }
    for edition, name, count in [('wen','D',294), ('shi','SHI',276), ('hongyi','HONGYI',268)]:
        scripts[f'<script src="assets/{edition}/glyphs.js"></script>'] = ('script', embed(edition, name, count, web, offline))
    files = [f for f in web.rglob('*') if f.is_file()]
    if len(files) > 20000 or any(f.stat().st_size > 25*1024*1024 for f in files):
        raise ValueError("Cloudflare Pages asset limits exceeded")
    if not offline:
        return
    for tag, (element, content) in scripts.items():
        assert page.count(tag) == 1, tag
        page = page.replace(tag, f'<{element}>\n{content}\n</{element}>')
    out = ROOT / 'dist' / 'offline' / 'sanpitsu.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, 'utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--web-only', action='store_true')
    args = parser.parse_args()
    dist = ROOT/'dist'
    dist.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=dist) as tmp:
        web = Path(tmp)/'web'
        build(web, not args.web_only)
        target = dist/'web'
        if target.exists():
            shutil.rmtree(target)
        web.rename(target)
