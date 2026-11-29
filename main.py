import argparse, re, sys, xml.etree.ElementTree as ET
from pathlib import Path
NS='http://www.w3.org/2000/svg'; XLINK='http://www.w3.org/1999/xlink'; ET.register_namespace('',NS); ET.register_namespace('xlink',XLINK)
BAD={'script','foreignObject'}

def local(tag): return tag.rsplit('}',1)[-1]
def clean_tree(node,prefix):
    for child in list(node):
        if local(child.tag) in BAD or local(child.tag)=='style': node.remove(child); continue
        clean_tree(child,prefix)
    for key in list(node.attrib):
        k=local(key).lower(); val=node.attrib[key]
        if k.startswith('on') or (k in ('href','src') and val and not val.startswith('#')) or (k=='style' and re.search(r'url\s*\(\s*https?:|@import',val,re.I)): del node.attrib[key]; continue
        if key=='id': node.attrib[key]=prefix+'-'+val
        else:
            node.attrib[key]=re.sub(r'url\(#([^)]+)\)',lambda m:'url(#'+prefix+'-'+m.group(1)+')',val)
            if key.endswith('}href') and node.attrib[key].startswith('#'): node.attrib[key]='#'+prefix+'-'+node.attrib[key][1:]

def build_sprite(files):
    root=ET.Element(f'{{{NS}}}svg',{'aria-hidden':'true'}); used=set()
    for path in files:
        tree=ET.parse(path); src=tree.getroot(); view=src.get('viewBox')
        if not view: raise ValueError(f'{path}: root SVG needs a viewBox.')
        ident=re.sub(r'[^a-z0-9-]+','-',Path(path).stem.lower()).strip('-') or 'icon'
        if ident in used: raise ValueError(f'Duplicate icon name: {ident}')
        used.add(ident); symbol=ET.SubElement(root,f'{{{NS}}}symbol',{'id':'icon-'+ident,'viewBox':view})
        for child in list(src): symbol.append(child)
        clean_tree(symbol,ident)
    return root

def main(argv=None):
    ap=argparse.ArgumentParser(description='Combine SVG icons into a symbol sprite; scripts and external references are removed.')
    ap.add_argument('folder',nargs='?',default='icons'); ap.add_argument('-o','--output',default='sprite.svg'); ap.add_argument('--self-test',action='store_true')
    a=ap.parse_args(argv)
    if a.self_test:
        import unittest; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('tests')); return 0 if r.wasSuccessful() else 1
    files=sorted(Path(a.folder).glob('*.svg'))
    if not files: print('error: no .svg files found',file=sys.stderr); return 2
    try: root=build_sprite(files); ET.indent(root,space='  '); ET.ElementTree(root).write(a.output,encoding='utf-8',xml_declaration=True
    )
    except (OSError,ET.ParseError,ValueError) as e: print(f'error: {e}',file=sys.stderr); return 2
    print(f'Wrote {len(files)} symbols to {a.output}')
    return 0
if __name__=='__main__': raise SystemExit(main())
