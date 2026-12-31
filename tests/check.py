"""Exercise both builds in a disposable site so tests never publish actual drafts."""
from pathlib import Path
from shutil import copytree, copy, which
from subprocess import run
from tempfile import TemporaryDirectory
from html.parser import HTMLParser
from base64 import b64decode
from xml.etree import ElementTree as ET
import sys
import json
import re

hugo = Path(which(sys.argv[1])).resolve()

class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        href = dict(attrs).get('href', '')
        if not href or href.startswith(('https:', 'http:', 'mailto:')):
            return
        path, _, anchor = href.partition('#')
        target = (self.root / path[1:] if path.startswith('/') else
                  self.page.parent / path if path else self.page)
        if target.is_dir():
            target = target / 'index.html'
        assert target.is_file(), (self.page, href)
        if anchor:
            assert f'id="{anchor}"' in target.read_text(), (self.page, href)

def check(root):
    homepage = (root/'index.html').read_text()
    assert homepage.index('id="professional"') < homepage.index('id="personal"')
    assert 'id="resume"' not in homepage and 'href="#resume"' not in homepage
    nav = re.search(r'<nav aria-label="Profile">(.*?)</nav>', homepage, re.S).group(1)
    assert re.search(r'>LinkedIn</a>\s*<span[^>]*>/</span>\s*<a href="[^"]*resume/Harsh_Singh_Resume\.pdf"[^>]*>Resume</a>', nav)
    assert not (root/'resume/index.html').exists()
    assert 'Senior software engineer' in homepage or 'senior software engineer' in homepage
    for ext in ('pdf', 'md'):
        rel = Path('resume') / f'Harsh_Singh_Resume.{ext}'
        assert (root/rel).read_bytes() == (Path('static')/rel).read_bytes()
    assert 'Harsh_Singh_Resume.pdf' in homepage
    assert (root/'CNAME').read_text().strip() == 'harshsingh.dev'
    if root.name == '_preview':
        assert not (root/'llms.txt').exists() and list(root.rglob('*.md')) == [root/'resume/Harsh_Singh_Resume.md']
    else:
        assert 'href="/llms.txt" target="_blank" rel="noopener">For Agents</a>' in homepage
        index = (root/'llms.txt').read_text()
        assert '\n\n## Resume\n' in index
        for rel in ('index.md', 'personal/index.md', 'professional/index.md', 'resume/Harsh_Singh_Resume.md', 'resume/Harsh_Singh_Resume.pdf', 'feed.xml'):
            assert f'(https://harshsingh.dev/{rel})' in index
        for path in [root/'llms.txt', *root.rglob('*.md')]:
            body = path.read_text()
            assert 'data:image/' not in body and '/images/' not in body and '<!--' not in body
            if path.suffix == '.md' and path.name != 'Harsh_Singh_Resume.md':
                link = '/' + path.relative_to(root).as_posix()
                assert f'type="text/markdown" href="{link}"' in path.with_suffix('.html').read_text()
    assert 'User-agent: *' in (root/'robots.txt').read_text()
    if root.name == '_preview':
        assert 'Disallow: /' in (root/'robots.txt').read_text()
    else:
        assert 'Sitemap: https://harshsingh.dev/sitemap.xml' in (root/'robots.txt').read_text()
        ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        urls = {node.text for node in ET.parse(root/'sitemap.xml').findall('s:url/s:loc', ns)}
        expected = {'https://harshsingh.dev/' + (
            '' if p == root/'index.html' else p.parent.relative_to(root).as_posix() + '/')
            for p in root.rglob('index.html')}
        assert urls == expected, (urls, expected)
        for rel in ('/professional/', '/personal/'):
            assert f'href="{rel}"' in homepage
        for url in ('https://www.linkedin.com/in/harshs08/', 'https://github.com/harshs08',
                    '/feed.xml', '/llms.txt'):
            assert f'href="{url}" target="_blank"' in homepage
        profile = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', homepage).group(1))
        assert profile['@type'] == 'ProfilePage'
        assert profile['mainEntity']['name'] == 'Harsh Singh'
        assert profile['mainEntity']['jobTitle'] == 'Senior software engineer'
        assert len(profile['mainEntity']['sameAs']) == 2
    for page in root.rglob('*.html'):
        parser = Links()
        parser.root, parser.page = root, page
        html = page.read_text()
        parser.feed(html)
        if root.name == '_preview':
            assert 'content="noindex,nofollow"' in html
            assert 'rel="canonical"' not in html and 'application/ld+json' not in html
        else:
            url = 'https://harshsingh.dev/' + ('' if page == root/'index.html'
                  else page.parent.relative_to(root).as_posix() + '/')
            assert f'rel="canonical" href="{url}"' in html
            assert f'property="og:url" content="{url}"' in html
            assert re.search(r'<meta name="description" content="[^"]+"', html)
            assert 'noindex' not in html
    return [item.text for item in ET.parse(root/'feed.xml').findall('.//item/title')]

for folder in ('_preview', '_site'):
    check(Path(folder))

class Portraits(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = {}

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == 'img' and attr.get('class') == 'portrait':
            prefix = 'data:image/webp;base64,'
            assert attr['src'].startswith(prefix), 'Preview must embed local photos'
            self.images[attr['alt']] = b64decode(attr['src'][len(prefix):], validate=True)

for section, alt, filename in [('professional', 'Harsh Singh', 'harsh.webp'), ('personal', 'Chapo', 'chapo.webp')]:
    photo = Path('static/images') / filename
    assert (Path('_site/images') / filename).read_bytes() == photo.read_bytes()
    for page in (Path('index.html'), Path(section) / 'index.html'):
        parser = Portraits()
        parser.feed((Path('_preview') / page).read_text())
        assert parser.images.get(alt) == photo.read_bytes(), 'Incorrect embedded portrait'
        html = (Path('_site') / page).read_text()
        assert f'src="/images/{filename}"' in html and f'alt="{alt}"' in html
assert {p.name for p in Path('_site/images').iterdir()} == {'harsh.webp', 'chapo.webp'}
for page in Path('_site').rglob('*.html'):
    assert 'data:image/' not in page.read_text() and 'local-photos/' not in page.read_text()

with TemporaryDirectory() as tmp:
    site = Path(tmp)
    for d in ('assets', 'layouts', 'static'):
        copytree(d, site/d)
    for cfg in ('hugo.toml', 'preview.toml'):
        copy(cfg, site/cfg)
    for path in Path('content').rglob('_index.md'):
        (site/path).parent.mkdir(parents=True, exist_ok=True)
        copy(path, site/path)
    for name, title, day, draft in [
        ('content/professional/first', 'API & security', 1, False),
        ('content/professional/second', 'Compatibility', 3, False),
        ('content/personal/coffee', 'Coffee', 2, False),
        ('drafts/personal/missing-flag', 'PrivateNote', 4, False),
        ('drafts/professional/test', 'PrivateEssay', 5, True),
        ('content/personal/hidden', 'PrivateFlag', 6, True),
    ]:
        path = site/(name+'.md')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f'+++\ntitle = "{title}"\ndate = 2024-01-{day:02}\ndraft = {str(draft).lower()}\n+++\nA & B.\n\n<!-- editorial note -->\n\n**Full text**\n\n[External](https://example.com/) and [Internal](https://harshsingh.dev/professional/).\n')
    for preview in (False,True):
        config = 'hugo.toml,preview.toml' if preview else 'hugo.toml'
        run([hugo, '--config', config, '--quiet', '--panicOnWarning'],cwd=site,check=True)
        root = site/('_preview' if preview else '_site')
        titles = check(root)
        home = (root/'index.html').read_text()
        work, life = home.split('id="personal"')
        assert work.index('Compatibility') < work.index('API &amp; security')
        assert 'Coffee' in life and 'Coffee' not in work
        assert ('PrivateEssay' in work) == preview
        assert ('PrivateNote' in life) == preview
        assert ('PrivateFlag' in life) == preview
        assert titles == ['Compatibility', 'Coffee', 'API & security'], titles
        if not preview:
            assert not any('Private' in p.read_text() for p in root.rglob('*')
                           if p.suffix in ('.html', '.xml', '.md', '.txt'))
            assert len(list(root.rglob('*.md'))) == 7
            index = (root/'llms.txt').read_text()
            for slug, title in [('professional/first', 'API & security'),
                                ('professional/second', 'Compatibility'),
                                ('personal/coffee', 'Coffee')]:
                url = f'https://harshsingh.dev/{slug}/'
                article = (root/slug/'index.md').read_text()
                listing = (root/slug.split('/')[0]/'index.md').read_text()
                link = f'[{title}]({url}index.md)'
                assert link in index and link in listing
                assert f'# {title}' in article and f'({url})' in article
                assert 'A & B.' in article and '**Full text**' in article
                assert 'editorial note' not in article and '+++' not in article
                rendered = (root/slug/'index.html').read_text()
                assert 'href="https://example.com/" target="_blank" rel="noopener noreferrer"' in rendered
                assert 'href="https://harshsingh.dev/professional/">' in rendered
                schema = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', rendered).group(1))
                assert schema['@type'] == 'BlogPosting' and schema['headline'] == title
                assert schema['url'] == url and schema['author']['name'] == 'Harsh Singh'
                assert schema['datePublished'].startswith('2024-01-')
                assert 'dateModified' in schema
            assert index.index('Compatibility') < index.index('API & security')
print('Passed section, ordering, link, RSS, Markdown, metadata, link targets, sitemap, domain and draft checks.')
