#!/usr/bin/env python3
"""Completa um post no ar com as assinaturas FK3D e DSM (PATCH so do content)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blogger_publish import BLOGS, ROOT, access_token, http, com_dsm
blog, pid = sys.argv[1], sys.argv[2]
tok = access_token(); H = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}
st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{BLOGS[blog]}/posts/{pid}", headers=H)
assert st == 200, txt[:300]
c = json.loads(txt)["content"]
if "fk3d-assinatura" not in c:
    c = c.rstrip() + "\n" + open(f"{ROOT}/tools/publicador/bloco_fk3d.html", encoding="utf-8").read()
c = com_dsm(c)
st, txt = http(f"https://www.googleapis.com/blogger/v3/blogs/{BLOGS[blog]}/posts/{pid}", json.dumps({"content": c}).encode(), H, "PATCH")
print("PATCH", st, txt[:200] if st != 200 else "OK")
sys.exit(0 if st == 200 else 1)
