from pathlib import Path
import shutil,os
os.environ.setdefault("DJANGO_SETTINGS_MODULE","festsite.settings")
import django
django.setup()
from django.test import Client
from fest.views import EVENTS
out=Path("cloudflare_dist")
if out.exists():shutil.rmtree(out)
out.mkdir()
routes=["","events/","about/","schedule/","contact/"]+[f"events/{e['slug']}/" for e in EVENTS]
client=Client()
for route in routes:
 r=client.get("/"+route)
 if r.status_code==200:
  dest=out/(route or "index.html")
  if route:dest.mkdir(parents=True,exist_ok=True);dest=dest/"index.html"
  dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(r.content)
shutil.copytree(Path("fest/static/fest"),out/"static"/"fest")
print(f"Static export complete: {len(routes)} pages in {out.resolve()}")
