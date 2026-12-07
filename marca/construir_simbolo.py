"""
Gera o símbolo da MizuLab (direção "Gota em movimento") como forma sólida: sem texto, máscara, traço ou filtro.

CONSTRUÇÃO (só arcos de círculo)
- Cabeça: um círculo cheio.
- Cauda: dois arcos que tocam a cabeça sem quina (tangentes) e se encontram numa ponta afiada,
  fora do círculo, apontando para frente.
    arco de fora   contém a cabeça e toca nela por dentro (lado de cima/esquerda)
    arco de dentro toca a cabeça por fora e corta a curva côncava (lado direito)
- O desenho é centralizado opticamente e ajustado para ocupar a mesma área em todas as versões.

O nome "MizuLab" usa a fonte Geist (SemiBold, Google Fonts, licença OFL) nas páginas.

Uso:  python construir_simbolo.py      (gera os SVGs nesta pasta e em web/)
"""
from math import hypot, atan2, pi, sqrt, cos, sin

AZUL, AZUL_FUNDO, TINTA, PAPEL, BRANCO = "#4d8dff", "#1f4fd1", "#0d0c0a", "#f2ede4", "#ffffff"


def f(n):
    s = f"{n:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _inter(c1, r1, c2, r2):
    (x1, y1), (x2, y2) = c1, c2
    d = hypot(x2 - x1, y2 - y1)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = sqrt(max(r1 * r1 - a * a, 0))
    xm, ym = x1 + a * (x2 - x1) / d, y1 + a * (y2 - y1) / d
    return [(xm + h * (y2 - y1) / d, ym - h * (x2 - x1) / d), (xm - h * (y2 - y1) / d, ym + h * (x2 - x1) / d)]


def _ang(c, p): return atan2(p[1] - c[1], p[0] - c[0])


def _span(c, p0, p1, horario):
    a0, a1 = _ang(c, p0), _ang(c, p1)
    return (a1 - a0) % (2 * pi) if horario else (a0 - a1) % (2 * pi)


def geometria(H, ra, T, Ro, Ri):
    """Devolve a lista de arcos [(centro, raio, de, até, horário)] da gota."""
    co = max(_inter(H, Ro - ra, T, Ro), key=lambda p: p[0] + p[1])
    ci = max(_inter(H, Ri + ra, T, Ri), key=lambda p: p[0])
    do = hypot(H[0] - co[0], H[1] - co[1])
    p1 = (co[0] + Ro * (H[0] - co[0]) / do, co[1] + Ro * (H[1] - co[1]) / do)
    di = hypot(ci[0] - H[0], ci[1] - H[1])
    p2 = (H[0] + ra * (ci[0] - H[0]) / di, H[1] + ra * (ci[1] - H[1]) / di)
    return [(co, Ro, T, p1, False), (H, ra, p1, p2, False), (ci, Ri, p2, T, True)]


def _caixa(arcos):
    xs, ys = [], []
    for c, r, p0, p1, hor in arcos:
        a0, sp = _ang(c, p0), _span(c, p0, p1, hor)
        for i in range(401):
            a = a0 + (sp if hor else -sp) * i / 400
            xs.append(c[0] + r * cos(a)); ys.append(c[1] + r * sin(a))
    return min(xs), min(ys), max(xs), max(ys)


def gota(H, ra, T, Ro, Ri, altura=80):
    """Path da gota, escalado para 'altura' e centralizado opticamente no quadro 100 x 100."""
    x0, y0, x1, y1 = _caixa(geometria(H, ra, T, Ro, Ri))
    k = altura / (y1 - y0)
    # centro óptico: a massa da gota está na cabeça, então o desenho sobe 1 unidade e vai 1 para a direita
    cx, cy = 50 + 1, 50 - 1
    tr = lambda p: ((p[0] - (x0 + x1) / 2) * k + cx, (p[1] - (y0 + y1) / 2) * k + cy)
    arcos = geometria(tr(H), ra * k, tr(T), Ro * k, Ri * k)
    d = f"M{f(arcos[0][2][0])} {f(arcos[0][2][1])}"
    for c, r, p0, p1, hor in arcos:
        large = 1 if _span(c, p0, p1, hor) > pi else 0
        d += f"A{f(r)} {f(r)} 0 {large} {1 if hor else 0} {f(p1[0])} {f(p1[1])}"
    return d + "Z"


PRINCIPAL = dict(H=(42, 61), ra=27, T=(86, 13), Ro=60, Ri=22)   # cauda longa e afiada (32px ou mais)
PEQUENA = dict(H=(42, 60), ra=28, T=(84, 14), Ro=56, Ri=26)     # cauda mais grossa (16–24px)


def simbolo_svg(params, cor, titulo, fundo=None, escala=1.0, raio=22, altura=80):
    d = gota(**params, altura=altura)
    corpo = f'<path fill="{cor}" d="{d}"/>'
    if fundo:
        k = escala
        corpo = (f'<rect width="100" height="100" rx="{raio}" fill="{fundo}"/>'
                 f'<g transform="translate({f(50 - 50 * k)} {f(50 - 50 * k)}) scale({k})">{corpo}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="MizuLab">\n'
            f"  <title>{titulo}</title>\n  {corpo}\n</svg>\n")


if __name__ == "__main__":
    import os
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs("web", exist_ok=True)
    arquivos = {
        "mizulab-simbolo.svg": simbolo_svg(PRINCIPAL, AZUL, "MizuLab — símbolo"),
        "mizulab-simbolo-fundo-claro.svg": simbolo_svg(PRINCIPAL, AZUL_FUNDO, "MizuLab — símbolo (fundos claros)"),
        "mizulab-simbolo-preto.svg": simbolo_svg(PRINCIPAL, TINTA, "MizuLab — símbolo (preto)"),
        "mizulab-simbolo-branco.svg": simbolo_svg(PRINCIPAL, BRANCO, "MizuLab — símbolo (branco)"),
        "mizulab-simbolo-pequeno.svg": simbolo_svg(PEQUENA, AZUL, "MizuLab — símbolo para 16–24px", altura=88),
        "mizulab-icone.svg": simbolo_svg(PEQUENA, AZUL, "MizuLab — ícone de app", fundo=TINTA, escala=.66),
        "web/icone-sangrado.svg": simbolo_svg(PEQUENA, AZUL, "MizuLab", fundo=TINTA, escala=.56, raio=0),
        "web/favicon.svg": simbolo_svg(PEQUENA, AZUL, "MizuLab", altura=92),
    }
    for nome, svg in arquivos.items():
        open(nome, "w", encoding="utf-8").write(svg)
        print("gerado", nome)
