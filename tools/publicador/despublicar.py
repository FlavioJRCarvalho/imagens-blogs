#!/usr/bin/env python3
"""Volta um post publicado para rascunho (reversivel: da para publicar de novo no Blogger).
Uso: despublicar.py <blog> </AAAA/MM/slug.html>"""
import json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blogger_publish import BLOGS, access_token, http
blog, path = sys.argv[1:3]
tok = access_token(); H = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}
st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{BLOGS[blog]}/posts/bypath?path={urllib.parse.quote(path)}", headers=H)
assert st == 200, txt[:300]
p = json.loads(txt); print("post:", p["title"], p["published"], p["url"])
st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{BLOGS[blog]}/posts/{p['id']}/revert", b"", H, "POST")
print("REVERT", st, "OK" if st == 200 else txt[:300]); sys.exit(0 if st == 200 else 1)
