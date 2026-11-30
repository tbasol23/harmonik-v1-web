# -*- coding: utf-8 -*-
import os, sys, tarfile

BASE = os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(os.path.join(BASE, "harmonik_radar")):
    tar_p = os.path.join(BASE, "harmonik_src.tar.gz")
    if os.path.exists(tar_p):
        with tarfile.open(tar_p, "r:gz") as t:
            t.extractall(BASE)

os.chdir(BASE)
sys.path.insert(0, BASE)
os.environ.setdefault("MPLBACKEND", "Agg")

from harmonik_radar.config import Settings
from harmonik_radar.dashboard import create_app
from harmonik_radar.radar import RadarService

port = int(os.environ.get("PORT", "3101"))
settings = Settings.load().with_overrides(web_host="0.0.0.0", web_port=port)
settings.ensure_dirs()
radar = RadarService(settings)
if os.environ.get("HARMONIK_TELEGRAM_AKTIF", "0") == "1":
    radar.start()
app = create_app(settings, radar=radar)

if __name__ == "__main__":
    from waitress import serve
    print(f"Harmonik v1 Cloud baslatiliyor: http://0.0.0.0:{port}", flush=True)
    serve(app, host="0.0.0.0", port=port, threads=6)
