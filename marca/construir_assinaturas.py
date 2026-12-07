"""
Gera as assinaturas da MizuLab (gota + nome) com o nome convertido em curvas.

- Fonte: Geist (marca/fonte/Geist-wght.ttf, licença SIL OFL 1.1), instância no peso 600 (SemiBold).
- Posição de cada letra: medida no navegador com a mesma configuração do site
  (Geist 600, espaçamento −4%, kerning ligado), em unidades de 1/1000 de em.
- Proporções iguais às do site: gota com 1,1 em; respiro de 0,3 em; o centro da gota alinhado
  com o centro da altura das maiúsculas.

Precisa da biblioteca fonttools:  python -m pip install --user fonttools
Uso:  python construir_simbolo.py && python construir_assinaturas.py
"""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

import construir_simbolo as cs

AQUI = os.path.dirname(os.path.abspath(__file__))
NOME = "MizuLab"
# origem de cada letra (unidades da fonte; medido no Chrome com letter-spacing -0.04em e kerning)
POSICOES = [0, 846, 1065, 1574.4, 2131.4, 2677.4, 3209.4]
LARGURA = 3790.4 + 40          # largura medida + o espaçamento negativo da última letra


def nome_em_curvas():
    fonte = TTFont(os.path.join(AQUI, "fonte", "Geist-wght.ttf"))
    fonte = instantiateVariableFont(fonte, {"wght": 600})
    glifos, cmap = fonte.getGlyphSet(), fonte.getBestCmap()
    cap = fonte["OS/2"].sCapHeight
    d = ""
    caixa = BoundsPen(glifos)
    for letra, x in zip(NOME, POSICOES):
        glifos[cmap[ord(letra)]].draw(TransformPen(caixa, (1, 0, 0, -1, x, 0)))
        caneta = SVGPathPen(glifos, ntos=lambda v: cs.f(v))
        # inverte o eixo y (fonte cresce para cima, SVG para baixo) e posiciona a letra
        glifos[cmap[ord(letra)]].draw(TransformPen(caneta, (1, 0, 0, -1, x, 0)))
        d += caneta.getCommands()
    global CAIXA_NOME
    CAIXA_NOME = caixa.bounds
    return d, cap


def svg(viewbox, corpo, titulo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-label="MizuLab">\n'
            f"  <title>{titulo}</title>\n{corpo}\n</svg>\n")


def caixa_gota():
    """Contorno real da gota dentro do quadro 100 x 100 (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = cs._caixa(cs.geometria(**cs.PRINCIPAL))
    k = 80 / (y1 - y0)
    w = (x1 - x0) * k
    return 51 - w / 2, 9, 51 + w / 2, 89


CAIXA_NOME = None


def caixa_nome(d):
    """Contorno real do nome, medido pela fonte (x0, y0, x1, y1)."""
    return CAIXA_NOME


def enquadrar(caixas, margem):
    """viewBox com a mesma margem nos quatro lados, a partir das caixas reais dos elementos."""
    x0 = min(c[0] for c in caixas) - margem; y0 = min(c[1] for c in caixas) - margem
    x1 = max(c[2] for c in caixas) + margem; y1 = max(c[3] for c in caixas) + margem
    return f"{cs.f(x0)} {cs.f(y0)} {cs.f(x1 - x0)} {cs.f(y1 - y0)}"


def gota_em(x, y, lado, cor):
    """Gota (quadro 100 x 100) posicionada em x, y com o tamanho 'lado'."""
    return (f'  <g transform="translate({cs.f(x)} {cs.f(y)}) scale({cs.f(lado / 100)})">'
            f'<path fill="{cor}" d="{cs.gota(**cs.PRINCIPAL)}"/></g>')


def horizontal(d, cap, cor_gota, cor_nome, titulo):
    em = 1000
    lado, respiro = 1.1 * em, 0.3 * em
    margem = 0.2 * em
    # centro da gota = centro da altura das maiúsculas; linha de base em y = 0
    centro = -cap / 2
    y_gota = centro - lado / 2
    x_nome = margem + lado + respiro
    corpo = (gota_em(margem, y_gota, lado, cor_gota) + "\n"
             f'  <path fill="{cor_nome}" transform="translate({cs.f(x_nome)} 0)" d="{d}"/>')
    g = caixa_gota(); n = caixa_nome(d); s = lado / 100
    caixas = [(margem + g[0] * s, y_gota + g[1] * s, margem + g[2] * s, y_gota + g[3] * s),
              (x_nome + n[0], n[1], x_nome + n[2], n[3])]
    return svg(enquadrar(caixas, margem), corpo, titulo)


def vertical(d, cap, cor_gota, cor_nome, titulo):
    em = 1000
    lado, respiro, margem = 2.2 * em, 0.35 * em, 0.25 * em
    g = caixa_gota(); n = caixa_nome(d); s = lado / 100
    # gota e nome centralizados pelos contornos reais; respiro medido do pé da gota ao topo do nome
    x_gota = -(g[0] + g[2]) / 2 * s
    y_base = g[3] * s + respiro - n[1]               # linha de base do nome
    x_nome = -(n[0] + n[2]) / 2
    corpo = (gota_em(x_gota, 0, lado, cor_gota) + "\n"
             f'  <path fill="{cor_nome}" transform="translate({cs.f(x_nome)} {cs.f(y_base)})" d="{d}"/>')
    caixas = [(x_gota + g[0] * s, g[1] * s, x_gota + g[2] * s, g[3] * s),
              (x_nome + n[0], y_base + n[1], x_nome + n[2], y_base + n[3])]
    return svg(enquadrar(caixas, margem), corpo, titulo)


def so_nome(d, cap, cor, titulo):
    corpo = f'  <path fill="{cor}" d="{d}"/>'
    return svg(enquadrar([caixa_nome(d)], 60), corpo, titulo)


if __name__ == "__main__":
    os.chdir(AQUI)
    d, cap = nome_em_curvas()
    A, AF, T, P, B = cs.AZUL, cs.AZUL_FUNDO, cs.TINTA, cs.PAPEL, cs.BRANCO
    arquivos = {
        "mizulab-horizontal.svg": horizontal(d, cap, AF, T, "MizuLab — assinatura horizontal (fundos claros)"),
        "mizulab-horizontal-escuro.svg": horizontal(d, cap, A, P, "MizuLab — assinatura horizontal (fundos escuros)"),
        "mizulab-horizontal-preto.svg": horizontal(d, cap, T, T, "MizuLab — assinatura horizontal (preto)"),
        "mizulab-horizontal-branco.svg": horizontal(d, cap, B, B, "MizuLab — assinatura horizontal (branco)"),
        "mizulab-vertical.svg": vertical(d, cap, AF, T, "MizuLab — assinatura vertical (fundos claros)"),
        "mizulab-vertical-escuro.svg": vertical(d, cap, A, P, "MizuLab — assinatura vertical (fundos escuros)"),
        "mizulab-nome.svg": so_nome(d, cap, T, "MizuLab — nome (preto)"),
        "mizulab-nome-branco.svg": so_nome(d, cap, B, "MizuLab — nome (branco)"),
    }
    for nome, conteudo in arquivos.items():
        open(nome, "w", encoding="utf-8").write(conteudo)
        print("gerado", nome)
