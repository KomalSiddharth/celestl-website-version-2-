"""Blog posts live in posts1.py and posts2.py. Order here = order on the blog page.
Optional field per post: hero="assets/blog/<slug>-hero.webp" to show a custom illustration at the top."""
from posts1 import POSTS1
from posts2 import POSTS2
POSTS = POSTS1 + POSTS2

import re as _re, math as _m
for _p in POSTS:
    _w = len(_re.sub(r"<[^>]+>", " ", _p["body"]).split()) + sum(len((q + " " + a).split()) for q, a in _p["faqs"])
    _p["read"] = f"{max(3, _m.ceil(_w / 200))} min"
