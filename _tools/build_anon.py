"""Build the anonymous library mirror.

Usage: python3 _tools/build_anon.py OUTDIR

Library only: books, field guides, quick-reference sheets, tables and study
notes. No credentials, names, contact links or store. Every PDF is copied
with its metadata cleared and any identifying text permanently redacted,
then the whole output is scanned; if anything identifying is left, the
script exits with an error and nothing should be published.
"""
import os, re, sys, shutil, glob, datetime, importlib.util
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..'))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(SRC, '_anon'))

# Files that never go on the mirror (whole documents tied to a person).
EXCLUDE = {
    'guides/allen-quach-resume.pdf',
    'guides/elec54a-industrial-electronics.pdf',      # names the instructor throughout
    'guides/electronic-devices-course-notes.pdf',     # names the instructor and course
}
# Files with a separate, already-cleaned copy to use here instead of the posted one.
OVERRIDE = {'notes/lower-back-exercises.pdf': os.path.join(HERE, 'clean', 'lower-back-exercises.pdf')}
# Text cut out of PDFs wherever it appears (longest first).
REDACT = [', matched to the IBEW-NEC Calcs 2026 workbook', 'IBEW-NEC Calcs 2026', 'Jim Uranga, ', ' (Mt. San Antonio College)', ', Mt. San Antonio College', 'Mt. San Antonio College', 'and on Joe Denny’s lectures.', 'and on Joe Denny\'s lectures.', 'Joe Denny’s', 'Joe Denny\'s', 'Joe Denny', 'Compiled by Allen Quach', 'Allen Ly Quach', 'Allen Quach', 'Quach', '郭李德', 'Uranga', 'Covina', 'msing-star']
# Anything matching this in the finished output blocks publishing.
BLOCK = re.compile(
    r'Quach|郭李德|Uranga|Denny|San Antonio College|ELEC ?54A|Covina|msing|linkedin\.com|zazzle|Local 11|Taft Electric|'
    r"\bAl's\b|Lew B\.? Disney|Dr\.? Disney|Disney, MD|"
    r'175770|59435|48366|2276925|2412239|265413390508|602298498|'
    r'\bAllen\b(?![- ]?(?:Bradley|wrench|key|head|screw))', re.I)


def scrub_pdf(src, dst):
    d = pymupdf.open(src)
    for page in d:
        hit = False
        for term in REDACT:
            for r in page.search_for(term):
                page.add_redact_annot(r, fill=(1, 1, 1)); hit = True
        # Course number: blank it by whole words (phrase search can be a letter off in justified text).
        words = page.get_text('words')
        for a, b in zip(words, words[1:]):
            if a[4] == 'ELEC' and b[4].startswith('54A') and a[5:7] == b[5:7]:
                for w in (a, b):
                    page.add_redact_annot(pymupdf.Rect(w[0] + .3, w[1] + 1, w[2] - .3, w[3] - 1), fill=(1, 1, 1))
                hit = True
        if hit:
            page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)
    title = (d.metadata or {}).get('title', '')
    meta = {k: '' for k in ('author', 'creator', 'producer', 'subject', 'keywords', 'title', 'creationDate', 'modDate', 'trapped')}
    if title and not BLOCK.search(title):
        meta['title'] = title
    d.set_metadata(meta)
    d.del_xml_metadata()
    d.save(dst, garbage=3, deflate=True, clean=True)
    d.close()


def check_pdf(path):
    d = pymupdf.open(path)
    bad = []
    for i, page in enumerate(d):
        for m in BLOCK.finditer(page.get_text()):
            bad.append(f'p{i+1}: {m.group(0)}')
    for k, v in (d.metadata or {}).items():
        if v and BLOCK.search(str(v)):
            bad.append(f'metadata {k}')
    if d.get_xml_metadata():
        bad.append('XMP metadata present')
    d.close()
    return bad


def scrub_xlsx(src, dst):
    """Copy a workbook with blank document properties (author, last editor, company)."""
    import zipfile
    core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/"></cp:coreProperties>')
    with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            data = zi.read(it.filename)
            if it.filename == 'docProps/core.xml':
                data = core.encode()
            elif it.filename == 'docProps/app.xml':
                data = re.sub(rb'<(Company|Manager)>.*?</\1>', b'', data)
            zo.writestr(it, data)


def check_xlsx(path):
    import zipfile
    bad = []
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if n.endswith('.xml') or n.endswith('.rels'):
                t = z.read(n).decode('utf-8', 'ignore')
                for m in set(BLOCK.findall(t)):
                    bad.append(f'{n}: {m}')
                if n == 'docProps/core.xml' and re.search(r'<dc:creator>|<cp:lastModifiedBy>', t):
                    bad.append('author property present')
    return bad


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    for sub in ('guides', 'notes'):
        os.makedirs(os.path.join(OUT, sub))
    for f in sorted(glob.glob(os.path.join(SRC, 'guides', '*.pdf')) + glob.glob(os.path.join(SRC, 'notes', '*.pdf'))):
        rel = os.path.relpath(f, SRC).replace(os.sep, '/')
        if rel not in EXCLUDE:
            scrub_pdf(OVERRIDE.get(rel, f), os.path.join(OUT, rel))
    for f in sorted(glob.glob(os.path.join(SRC, 'guides', '*.xlsx')) + glob.glob(os.path.join(SRC, 'notes', '*.xlsx'))):
        rel = os.path.relpath(f, SRC).replace(os.sep, '/')
        if rel not in EXCLUDE:
            scrub_xlsx(f, os.path.join(OUT, rel))

    # Web apps: self-contained pages, copied as they are and scanned below.
    for f in sorted(glob.glob(os.path.join(SRC, 'notes', '*.html')) + glob.glob(os.path.join(SRC, 'guides', '*.html'))):
        rel = os.path.relpath(f, SRC).replace(os.sep, '/')
        if rel not in EXCLUDE:
            shutil.copyfile(f, os.path.join(OUT, rel))

    # Reuse the personal site's card definitions, with page counts/sizes read from the scrubbed copies.
    os.environ['SITE_ROOT'] = OUT
    spec = importlib.util.spec_from_file_location('sitebuild', os.path.join(HERE, 'build.py'))
    b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)

    side = b.SIDE
    # Drop the store section and any card that links an excluded file.
    side = re.sub(r'<h2 id="cards".*?</article>\n', '', side, flags=re.S)
    def keep(m):
        a = m.group(0)
        return '' if any(x in a for x in EXCLUDE) or 'zazzle' in a.lower() else a
    side = re.sub(r'<article\b.*?</article>\n?', keep, side, flags=re.S)
    side = side.replace('<aside id="guides" style="flex:1 1 280px;display:flex;flex-direction:column;gap:16px;align-self:flex-start">',
                        '<div id="guides" class="lib">', 1)
    side = side.rsplit('</aside>', 1)[0] + '</div>'

    ns = re.sub(r'<article\b.*?</article>\n?', keep, ''.join(b.NS), flags=re.S)
    month = datetime.date.today().strftime('%B %Y')
    E, BTNH = b.E, b.BTNH
    head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<meta name="referrer" content="no-referrer">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@500&amp;display=swap" rel="stylesheet">
<style>body{{margin:0}} a:focus-visible{{outline:3px solid #7FB0F0;outline-offset:2px}}
.lib{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;align-items:stretch}}
.lib>h2,.lib>p{{grid-column:1/-1}}</style>
</head>
<body>
<div style="background:#F4F5F7;font-family:'IBM Plex Sans',system-ui,sans-serif;color:#1C2430;padding:0 0 48px;min-height:100vh">'''

    def header(eyebrow, h1, lede, buttons, extra=''):
        btns = ''.join(f'<a href="{h}" style="{BTNH};' + ('background:#FFFFFF;color:#1C2430' if i == 0 else 'border:1px solid #6B7A8F;color:#FFFFFF') + f'">{l}</a>'
                       for i, (l, h) in enumerate(buttons))
        return f'''<header style="background:#1C2430;color:#FFFFFF;padding:48px 24px 40px">
<div style="max-width:1120px;margin:0 auto;display:flex;flex-direction:column;gap:12px">
<div style="font-size:13px;font-weight:600;letter-spacing:0.12em;text-transform:uppercase;color:#C9D3E0">{eyebrow}</div>
<h1 style="margin:0;font-size:40px;line-height:1.1;font-weight:700">{h1}</h1>
<p style="margin:0;max-width:720px;font-size:17px;line-height:1.5;color:#DCE3EC">{lede}</p>
<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:12px">{btns}</div>
{extra}</div></header>'''

    footer = f'<footer style="border-top:1px solid #D8DDE4;padding-top:20px;font-size:13px;line-height:1.5;color:#4A5565">Shared for study. Check against the current code, your employer\'s procedures and your course materials. Updated {month}.</footer>'

    index = head.replace('{title}', 'Field Library') + header(
        'Field library', 'Field References &amp; Study Notes',
        'Books, field guides, quick-reference sheets and study notes for electrical, instrumentation, water, HVAC and pipe work. Free to read and print.',
        [('Books &amp; field guides', '#guides'), ('Tables', '#tables'), ('Full library', 'notes.html')], b.SEARCH_FORM
    ) + f'''<main style="max-width:1120px;margin:0 auto;padding:40px 24px 0;display:flex;flex-direction:column;gap:40px">
{side}
{footer}
</main></div></body></html>
'''
    notes = head.replace('{title}', 'Field Library — Full Library') + header(
        'Full library', 'The Full Library',
        'Trade books, quick-reference sheets and jobsite field notes, plus study guides in math, science, languages and writing.',
        [('← Field library', 'index.html')], b.SEARCH_BOX
    ) + f'''<main style="max-width:1120px;margin:0 auto;padding:40px 24px 0;display:flex;flex-direction:column;gap:40px">
{b.JUMP}
{ns}
{footer}
</main>{b.SEARCH_JS}</div></body></html>
'''
    open(os.path.join(OUT, 'index.html'), 'w').write(index)
    open(os.path.join(OUT, 'notes.html'), 'w').write(notes)
    open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')

    # Only keep PDFs the pages actually link.
    linked = set(re.findall(r'href="((?:guides|notes)/[^"]+)"', index + notes))
    for f in glob.glob(os.path.join(OUT, '*', '*.pdf')) + glob.glob(os.path.join(OUT, '*', '*.xlsx')) + glob.glob(os.path.join(OUT, '*', '*.html')):
        if os.path.relpath(f, OUT).replace(os.sep, '/') not in linked:
            os.remove(f)

    # Final check: block publishing if anything identifying remains.
    problems = []
    for name in ('index.html', 'notes.html'):
        for m in BLOCK.finditer(open(os.path.join(OUT, name)).read()):
            problems.append(f'{name}: {m.group(0)}')
    for rel in sorted(linked):
        p = os.path.join(OUT, rel)
        if not os.path.exists(p):
            problems.append(f'missing file: {rel}')
        elif rel.endswith('.pdf'):
            problems += [f'{rel} {x}' for x in check_pdf(p)]
        elif rel.endswith('.xlsx'):
            problems += [f'{rel} {x}' for x in check_xlsx(p)]
        elif rel.endswith('.html'):
            t = open(p, encoding='utf-8').read()
            problems += [f'{rel}: {m}' for m in sorted({m.group(0) for m in BLOCK.finditer(t)})]
            if 'noindex' not in t:
                problems.append(f'{rel}: no noindex tag')
        else:
            problems.append(f'unsupported file linked: {rel}')
    if problems:
        print('NOT SAFE TO PUBLISH:'); [print('  ' + x) for x in problems]
        sys.exit(1)
    print(f'ok: {len(linked)} files, check passed')


if __name__ == '__main__':
    main()
