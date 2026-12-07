"""
Exporta os ícones da web a partir dos SVGs gerados por construir_simbolo.py.

Desenha cada SVG com o Google Chrome (ou Microsoft Edge) em modo sem janela e monta o favicon.ico
com a biblioteca Pillow.  Se o navegador estiver em outro lugar, informe o caminho na variável
de ambiente CHROME.

Precisa de:  python -m pip install --user pillow
Uso:         python construir_simbolo.py && python exportar_icones.py
"""
import json, os, shutil, subprocess, tempfile
from pathlib import Path
from PIL import Image

WEB = Path(__file__).resolve().parent / "web"
CANDIDATOS = [
    os.environ.get("CHROME", ""),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome") or "", shutil.which("chromium") or "",
]
NAVEGADOR = next((c for c in CANDIDATOS if c and Path(c).exists()), None)
if not NAVEGADOR:
    raise SystemExit("Chrome ou Edge não encontrado. Informe o caminho na variável CHROME.")


def png(svg, saida, lado):
    """Desenha o SVG num PNG quadrado de 'lado' pixels, com fundo transparente."""
    svg = (WEB / svg).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        pagina = Path(tmp) / "icone.html"
        pagina.write_text(
            "<!doctype html><style>html,body{margin:0;background:transparent}"
            f"img{{display:block;width:{lado}px;height:{lado}px}}</style>"
            f'<img src="{svg.as_uri()}">', encoding="utf-8")
        destino = (WEB / saida).resolve()
        subprocess.run([NAVEGADOR, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--default-background-color=00000000", "--allow-file-access-from-files",
                        f"--user-data-dir={Path(tmp) / 'perfil'}",
                        f"--window-size={lado},{lado}", f"--screenshot={destino}", pagina.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    # garante o tamanho exato (a janela pode incluir bordas em algumas versões)
    with Image.open(destino) as im:
        im.crop((0, 0, lado, lado)).save(destino)
    print("gerado", saida)


png("../mizulab-icone.svg", "icon-192.png", 192)
png("../mizulab-icone.svg", "icon-512.png", 512)
png("icone-sangrado.svg", "apple-touch-icon.png", 180)
png("icone-sangrado.svg", "maskable-512.png", 512)

# favicon.ico com 16, 32 e 48 px a partir de um desenho grande do favicon.svg
png("favicon.svg", "_favicon-256.png", 256)
with Image.open(WEB / "_favicon-256.png") as im:
    im.save(WEB / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
(WEB / "_favicon-256.png").unlink()
print("gerado favicon.ico")

manifesto = {
    "name": "MizuLab", "short_name": "MizuLab",
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
    "theme_color": "#0d0c0a", "background_color": "#0d0c0a", "display": "standalone",
}
(WEB / "site.webmanifest").write_text(json.dumps(manifesto, indent=2, ensure_ascii=False), encoding="utf-8")
print("gerado site.webmanifest")
