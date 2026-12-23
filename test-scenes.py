"""Run with Python 3.9+ and Pandoc on PATH. No network or extra modules."""
from pathlib import Path
import os
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from zipfile import ZipFile

root = Path(__file__).resolve().parent
pandoc = os.environ.get('PANDOC', 'pandoc')
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def convert(text, dest, filtered=True):
    args = [pandoc, '-f', 'markdown', '-o', str(dest)]
    if filtered:
        args.append('--lua-filter=' + str(root / 'sprig-scenes.lua'))
    subprocess.run(args, input=text.encode(), check=True)
    if dest.suffix == '.docx':
        with ZipFile(dest) as f:
            return ET.fromstring(f.read('word/document.xml'))
    return dest.read_text(encoding='utf8')

def text(p):
    return ''.join(n.text or '' for n in p.findall('.//w:t', ns))

def markers(doc):
    rules = [p for p in doc.findall('w:body/w:p', ns) if text(p) == '***']
    for p in rules:
        props = p.find('w:pPr', ns)
        assert props.find('w:jc', ns).get('{%s}val' % ns['w']) == 'center'
        assert props.find('w:keepNext', ns) is not None
        assert props.find('w:ind', ns).get('{%s}firstLine' % ns['w']) == '0'
    return len(rules)

with tempfile.TemporaryDirectory() as folder:
    docx = Path(folder) / 'sample chapter.docx'
    html = Path(folder) / 'sample chapter.html'
    ferry = (root / 'last-ferry.md').read_text(encoding='utf8')
    before = convert(ferry, docx, False)
    after = convert(ferry, docx)
    assert markers(before) == 0 and markers(after) == 1
    assert [text(p) for p in before.findall('w:body/w:p', ns) if text(p)] == [
        text(p) for p in after.findall('w:body/w:p', ns) if text(p) != '***']
    assert convert(ferry, html) == convert(ferry, html, False)
    for rule in ['***', '* * *', '---', '___']:
        assert markers(convert('First.\n\n' + rule + '\n\nSecond.', docx)) == 1
    nested = 'First.\n\n> Quoted.\n>\n> ***\n>\n> End.\n\n```\n*** sample\n```\n\n*Italic* and **bold**.\n'
    assert markers(convert(nested, docx)) == 0
    assert ET.tostring(convert(nested, docx)) == ET.tostring(convert(nested, docx, False))
    multi = convert(ferry + '\n\n***\n\nThe end.\n', docx)
    assert markers(multi) == 2
    assert 'The end.' in text(multi)
print('Passed DOCX scene markers, body text, nested rules, code, HTML and multiple scenes.')
