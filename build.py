#!/usr/bin/env python3
"""Arma el sitio publicable en dist/ y la versión de vista previa (preview.html)."""
import pathlib
import re
import shutil

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
DIST = ROOT / "dist"

TEAL = (15, 118, 110)
WHITE = (255, 255, 255)
GOLD = (253, 230, 138)


def icon(size: int, path: pathlib.Path, pad: float = 0.0) -> None:
    """Dibuja el ícono (barras + moneda). pad>0 deja margen extra para el ícono 'maskable'."""
    im = Image.new("RGB", (size, size), TEAL)
    d = ImageDraw.Draw(im)
    u = size / 108 * (1 - pad * 2)
    off = size * pad
    for bx, by, bw, bh in [(30, 64, 10, 14), (49, 52, 10, 26), (68, 38, 10, 40)]:
        d.rectangle([off + bx * u, off + by * u, off + (bx + bw) * u, off + (by + bh) * u], fill=WHITE)
    cx, cy, r = 32, 34, 4
    d.ellipse([off + (cx - r) * u, off + (cy - r) * u, off + (cx + r) * u, off + (cy + r) * u], fill=GOLD)
    im.save(path)


def main() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()

    app = (SRC / "app.html").read_text(encoding="utf-8")

    # ---- Sitio real (para alojar) ----
    head_re = re.compile(r'^(<title>.*?</title>)\n(?:<meta name="claude:[^>]*>\n)*', re.S)
    m = head_re.match(app)
    title = m.group(1)
    rest = app[m.end():]
    rest = rest.replace("<!--CONFIG-->", '<script src="config.js"></script>')
    rest = rest.replace(
        "<!--SW-->",
        "if('serviceWorker' in navigator&&location.protocol.indexOf('http')===0){"
        "window.addEventListener('load',function(){navigator.serviceWorker.register('sw.js').catch(function(){})})}",
    )
    # separamos head (link/style) y body para que el HTML sea válido
    head_part, body_part = split_head_body(rest)
    page = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{title}
<meta name="description" content="Controlá tus gastos y presupuesto en pesos. Gratis, sin registro, tus datos quedan en tu celular.">
<meta name="theme-color" content="#0f766e">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="GastoClaro">
<style>:root{{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}[hidden]{{display:none!important}}</style>
{head_part}
</head>
<body>
{body_part}
</body>
</html>
"""
    (DIST / "index.html").write_text(page, encoding="utf-8")

    for name in ["config.js", "sw.js", "manifest.webmanifest", "privacidad.html"]:
        shutil.copy(SRC / name, DIST / name)
    icon(192, DIST / "icon-192.png")
    icon(512, DIST / "icon-512.png")
    icon(512, DIST / "icon-maskable-512.png", pad=0.08)
    icon(180, DIST / "apple-touch-icon.png")

    # ---- Vista previa (formato de Artifact: sin doctype/head, config inline, sin service worker) ----
    cfg = (SRC / "config.js").read_text(encoding="utf-8")
    cfg = cfg.replace("demoMode: true,", "demoMode: true,\n  noDownload: true,")
    prev = app.replace("<!--CONFIG-->", "<script>\n" + cfg + "\n</script>").replace("<!--SW-->", "")
    (ROOT / "preview.html").write_text(prev, encoding="utf-8")
    print("ok:", sorted(p.name for p in DIST.iterdir()))


def split_head_body(rest: str):
    """Los <link> y el <style> iniciales van al head; desde el primer <div class="wrap"> es body."""
    i = rest.index('<div class="wrap">')
    return rest[:i].strip(), rest[i:].strip()


if __name__ == "__main__":
    main()
