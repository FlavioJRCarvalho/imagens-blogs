#!/usr/bin/env python3
"""Troca a imagem de capa de um post no ar (PATCH so do content).
Uso: trocar_capa.py <blog> </AAAA/MM/slug.html> <trecho_antigo> <trecho_novo>"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blogger_publish import BLOGS, access_token, http
import urllib.parse
blog, path, old, new = sys.argv[1:5]
tok = access_token(); H = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}
st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{BLOGS[blog]}/posts/bypath?path={urllib.parse.quote(path)}", headers=H)
assert st == 200, txt[:300]
p = json.loads(txt); c = p["content"]
assert old in c, "trecho antigo nao encontrado (ja trocado?)"
c = c.replace(old, new)
st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{BLOGS[blog]}/posts/{p['id']}", json.dumps({"content": c}).encode(), H, "PATCH")
print("PATCH", st, "OK" if st == 200 else txt[:300]); sys.exit(0 if st == 200 else 1)
