#!/usr/bin/env python3
"""Publica posts do Blogger pela API oficial, sem depender do PC.
Fila: fila/<blog>/AAAA-MM-DD-slug.html + AAAA-MM-DD-slug.json
JSON: {"title": "...", "labels": ["A","B"], "publish_at": "2026-12-20T17:47:00-03:00"}
Um post so e publicado quando publish_at <= agora. Depois vai para publicados/.
Segredos (GitHub Actions): GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REFRESH_TOKEN
"""
import json, os, sys, glob, shutil, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timezone, timedelta

BLOGS = {"lucrozen": "6187271416197924918", "universo3d": "3336905599622405579"}
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DSM_BLOCO = (
    '<div id="dsm-assinatura" style="border-top:1px solid #d0d7de;margin-top:16px;padding-top:16px;'
    'font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.6;overflow:hidden;">'
    '<a href="https://www.youtube.com/@DinheiroSemMascara26" rel="noopener" target="_blank">'
    '<img alt="Logo Dinheiro Sem Máscara" height="96" width="96" loading="lazy" '
    'src="https://yt3.googleusercontent.com/gw1y2pZH9TfRoofs_KBnJA4TLrWNr8Q2RQR1bxhcMHWq4NnOM3btvEAG5mKv56B1isXiwfDr=s200-c-k-c0x00ffffff-no-rj" '
    'style="float:left;margin:0 16px 8px 0;border-radius:50%;"></a>'
    '<p><strong>Dinheiro Sem Máscara: a verdade sobre dinheiro, golpes e dívidas</strong></p>'
    '<p>&#8594; <a href="https://www.youtube.com/@DinheiroSemMascara26" rel="noopener" target="_blank">'
    'Assista no YouTube: @DinheiroSemMascara26</a></p>'
    '<p>&#8594; <a href="https://www.tiktok.com/@dinheirosemmascara26" rel="noopener" target="_blank">'
    'Siga no TikTok: @dinheirosemmascara26</a></p></div>')

def com_dsm(html):
    """Garante o bloco Dinheiro Sem Máscara no fim do post (o gadget do Layout
    nao roda no celular; o gadget ignora se o id dsm-assinatura ja existe)."""
    return html if "dsm-assinatura" in html else html.rstrip() + "\n" + DSM_BLOCO

def http(url, data=None, headers=None, method=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()

def access_token():
    body = urllib.parse.urlencode({
        "client_id": os.environ["GOOGLE_CLIENT_ID"],
        "client_secret": os.environ["GOOGLE_CLIENT_SECRET"],
        "refresh_token": os.environ["GOOGLE_REFRESH_TOKEN"],
        "grant_type": "refresh_token"}).encode()
    st, txt = http("https://oauth2.googleapis.com/token", body,
                   {"Content-Type": "application/x-www-form-urlencoded"})
    if st != 200:
        sys.exit(f"ERRO token ({st}): {txt[:300]}")
    return json.loads(txt)["access_token"]

def main(dry=False):
    # O cron do GitHub falha com frequencia: as tarefas disparam o robo na hora,
    # entao um post com horario nas proximas 8h ja conta como vencido.
    now = datetime.now(timezone.utc) + timedelta(hours=8)
    pend = []
    for blog in BLOGS:
        for j in sorted(glob.glob(f"{ROOT}/fila/{blog}/*.json")):
            meta = json.load(open(j, encoding="utf-8"))
            when = datetime.fromisoformat(meta["publish_at"])
            if when.tzinfo is None:
                sys.exit(f"{j}: publish_at precisa de fuso (ex.: -03:00)")
            if when <= now:
                pend.append((blog, j, meta))
    print(f"{len(pend)} post(s) prontos para publicar")
    if not pend or dry:
        for b, j, m in pend: print(" -", b, m["title"])
        return
    tok = access_token()
    erros = 0
    for blog, j, meta in pend:
        html = open(j[:-5] + ".html", encoding="utf-8").read()
        payload = {"kind": "blogger#post", "title": meta["title"], "content": com_dsm(html),
                   "labels": meta.get("labels", [])}
        st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{BLOGS[blog]}/posts?isDraft=false",
                       json.dumps(payload).encode(),
                       {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
        if st != 200:
            print(f"ERRO {blog} {meta['title']} ({st}): {txt[:300]}"); erros += 1; continue
        url = json.loads(txt)["url"]
        chk, _ = http(url)
        print(f"OK {blog}: {url} (HTTP {chk})")
        dest = f"{ROOT}/publicados/{blog}"
        os.makedirs(dest, exist_ok=True)
        meta["url"] = url
        json.dump(meta, open(j, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        shutil.move(j, dest); shutil.move(j[:-5] + ".html", dest)
    if erros: sys.exit(1)

def backfill(apply=False):
    """Inclui o bloco DSM nos posts ja publicados que nao o tem (PATCH so do content)."""
    tok = access_token()
    H = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}
    for blog, bid in BLOGS.items():
        posts, page = [], ""
        while True:
            st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{bid}/posts?status=live&fetchBodies=true&maxResults=100{page}", headers=H)
            if st != 200: sys.exit(f"ERRO listar {blog} ({st}): {txt[:300]}")
            d = json.loads(txt); posts += d.get("items", [])
            if not d.get("nextPageToken"): break
            page = "&pageToken=" + d["nextPageToken"]
        falta = [x for x in posts if "dsm-assinatura" not in x.get("content", "")]
        print(f"{blog}: {len(posts)} posts no ar, {len(falta)} sem o bloco")
        for x in falta:
            print(" -", x["title"], x["url"])
            if apply:
                st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{bid}/posts/{x['id']}",
                               json.dumps({"content": com_dsm(x["content"])}).encode(), H, "PATCH")
                print("   ", "OK" if st == 200 else f"ERRO {st}: {txt[:200]}")

if __name__ == "__main__":
    if "--backfill" in sys.argv:
        backfill(apply="--apply" in sys.argv)
    else:
        main(dry="--dry" in sys.argv)
