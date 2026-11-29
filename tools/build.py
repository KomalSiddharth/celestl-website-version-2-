import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import layout, home, inner
home.build()
inner.build_all()
layout.write_sitemap()
print("Built", len(layout.PAGES), "pages")
