import tempfile, unittest, xml.etree.ElementTree as ET
from pathlib import Path
from main import build_sprite
class SpriteTests(unittest.TestCase):
    def test_prefix_and_remove_script(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'home.svg'; p.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><script>alert(1)</script><path id="p" d="M0 0" onclick="x()" fill="url(#p)"/></svg>')
            root=build_sprite([p]); raw=ET.tostring(root,encoding='unicode'); self.assertIn('icon-home',raw); self.assertNotIn('script',raw); self.assertNotIn('onclick',raw); self.assertIn('home-p',raw)
    def test_requires_viewbox(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'x.svg'; p.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
            with self.assertRaises(ValueError): build_sprite([p])
if __name__=='__main__': unittest.main()
