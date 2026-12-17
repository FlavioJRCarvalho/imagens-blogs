#!/usr/bin/env python3
"""Relatorio de leitura do Blogger (API oficial, so leitura): ultimos posts de cada blog
com checagem de capa, assinatura FK3D, bloco DSM, links e palavras."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blogger_publish import BLOGS, access_token, http

N = int(os.environ.get("N_POSTS", "5"))
tok = access_token()
H = {"Authorization": f"Bearer {tok}"}
for blog, bid in BLOGS.items():
    st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{bid}", headers=H)
    info = json.loads(txt) if st == 200 else {}
    print(f"== {blog}: {info.get('posts',{}).get('totalItems','?')} posts, {info.get('url')}")
    st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{bid}/posts?status=live&fetchBodies=true&maxResults={N}&orderBy=published", headers=H)
    if st != 200: print("ERRO", st, txt[:200]); continue
    for p in json.loads(txt).get("items", []):
        c = p.get("content", "")
        texto = re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[\s\S]*?</\1>", " ", c))
        print(f"- {p['published']} | {p['title']}\n  {p['url']}\n  palavras={len(texto.split())} capa_img={'<img' in c} fk3d={'fk3d-assinatura' in c} dsm={'dsm-assinatura' in c} "
              f"dsm_yt={'DinheiroSemMascara26' in c} dsm_tiktok={'dinheirosemmascara26' in c} comentarios={p.get('replies',{}).get('totalItems')}")
