#!/usr/bin/env python3
"""Confere os blogs (API do Blogger, leitura) e o site fk3dprints.com.br (publico) e grava STATUS-BLOGS.md.
Sai com erro (1) se achar problema, para o GitHub avisar por e-mail."""
import json, os, re, sys, glob, urllib.request
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blogger_publish import BLOGS, ROOT, access_token, http

BR = timezone(timedelta(hours=-3))
agora = datetime.now(BR)
linhas, problemas = [], []
def ok(c, msg):
    if not c: problemas.append(msg)
    return "OK" if c else "PROBLEMA"

tok = access_token(); H = {"Authorization": f"Bearer {tok}"}
for blog, bid in BLOGS.items():
    st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{bid}/posts?status=live&fetchBodies=true&maxResults=3&orderBy=published", headers=H)
    linhas.append(f"## {blog}")
    if st != 200:
        problemas.append(f"{blog}: erro API {st}"); linhas.append(f"- ERRO API {st}"); continue
    items = json.loads(txt).get("items", [])
    for p in items:
        c = p.get("content", "")
        capa, fk, dsm = "<img" in c, "fk3d-assinatura" in c, "dsm-assinatura" in c
        r = ok(capa and fk and dsm, f"{blog}: '{p['title']}' sem capa/assinatura/bloco DSM")
        linhas.append(f"- {r} {p['published'][:16]} {p['title']} ({p['url']}) capa={capa} fk3d={fk} dsm={dsm}")
    if items:
        ult = datetime.fromisoformat(items[0]["published"])
        horas = (agora - ult).total_seconds() / 3600
        # LZ publica todo dia, U3D ter/qui/sab
        limite = 30 if blog == "lucrozen" else 80
        linhas.append(f"- ultimo post ha {horas:.0f}h (limite {limite}h): {ok(horas <= limite, f'{blog}: sem post novo ha {horas:.0f}h')}")
    fila = glob.glob(f"{ROOT}/fila/{blog}/*.json")
    atrasados = []
    for j in fila:
        m = json.load(open(j, encoding="utf-8"))
        if datetime.fromisoformat(m["publish_at"]) < agora - timedelta(hours=3): atrasados.append(os.path.basename(j))
    linhas.append(f"- fila: {len(fila)} post(s); atrasados >3h: {len(atrasados)} {ok(not atrasados, f'{blog}: fila travada {atrasados}')}")

# site fk3d (WordPress, publico)
linhas.append("## fk3dprints.com.br")
for url in ["https://fk3dprints.com.br/", "https://fk3dprints.com.br/produtos/", "https://fk3dprints.com.br/ads.txt"]:
    st, _ = http(url, headers={"User-Agent": "Mozilla/5.0"})
    linhas.append(f"- {url}: HTTP {st} {ok(st == 200, f'fk3d: {url} respondeu {st}')}")
st, txt = http("https://fk3dprints.com.br/wp-json/wp/v2/posts?per_page=3&_fields=date,title,link", headers={"User-Agent": "Mozilla/5.0"})
if st == 200:
    ps = json.loads(txt)
    for p in ps: linhas.append(f"- post {p['date'][:16]} {re.sub('<[^>]+>','',p['title']['rendered'])} ({p['link']})")
    ult = datetime.fromisoformat(ps[0]["date"]).replace(tzinfo=BR)
    h = (agora - ult).total_seconds() / 3600
    linhas.append(f"- ultimo post ha {h:.0f}h (limite 100h): {ok(h <= 100, f'fk3d: sem post novo ha {h:.0f}h')}")
else:
    problemas.append(f"fk3d: API de posts {st}"); linhas.append(f"- API de posts: HTTP {st}")

cab = [f"# Status dos blogs e do site", f"Atualizado: {agora:%d/%m/%Y %H:%M} (Brasilia)", ""]
res = ["**Tudo certo.**"] if not problemas else ["**PROBLEMAS:**"] + [f"- {x}" for x in problemas]
open(f"{ROOT}/STATUS-BLOGS.md", "w", encoding="utf-8").write("\n".join(cab + res + [""] + linhas) + "\n")
print("\n".join(cab + res + [""] + linhas))
sys.exit(1 if problemas else 0)
