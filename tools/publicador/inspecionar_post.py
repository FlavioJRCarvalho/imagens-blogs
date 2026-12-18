#!/usr/bin/env python3
"""Salva em _posts/inspecao-<id>.html o conteudo de um post no ar do Blogger (leitura)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blogger_publish import BLOGS, ROOT, access_token, http
blog, trecho = sys.argv[1], sys.argv[2].lower()
tok = access_token(); H = {"Authorization": f"Bearer {tok}"}
st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{BLOGS[blog]}/posts?status=live&fetchBodies=true&maxResults=15&orderBy=published", headers=H)
for p in json.loads(txt).get("items", []):
    if trecho in p["title"].lower():
        os.makedirs(f"{ROOT}/_posts", exist_ok=True)
        open(f"{ROOT}/_posts/inspecao-{p['id']}.html", "w", encoding="utf-8").write(p["content"])
        json.dump({"id": p["id"], "title": p["title"], "url": p["url"], "labels": p.get("labels", []), "published": p["published"]},
                  open(f"{ROOT}/_posts/inspecao-{p['id']}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("achado", p["id"], p["title"])
