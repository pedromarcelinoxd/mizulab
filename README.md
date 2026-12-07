# MizuLab

Site da MizuLab, estúdio de criação de sites sob medida para negócios.

**No ar:** https://mizulab.vercel.app

## Estrutura

| Caminho | O que é |
| --- | --- |
| `index.html`, `styles.css`, `script.js` | O site (HTML, CSS e JavaScript puros, sem build) |
| `config.js` | **Contatos e projetos demonstrativos**: WhatsApp, e-mail, redes sociais e a lista de projetos |
| `marca/` | Identidade visual: símbolo, assinaturas, ícones e o guia da marca (`marca/index.html`) |
| `marca/construir_simbolo.py` | Gera o símbolo (a gota) e os ícones a partir da geometria |
| `marca/construir_assinaturas.py` | Gera as assinaturas com o nome em curvas (fonte Geist, em `marca/fonte/`, licença OFL) |
| `marca/exportar_icones.py` | Exporta favicon e ícones PNG (usa o Chrome ou o Edge e a biblioteca Pillow) |

## Ver localmente

```bash
python -m http.server 5173
```

Depois abra http://localhost:5173.

## Editar contatos e projetos

Tudo fica em `config.js`. Campos vazios não aparecem no site.

## Publicar

O repositório está conectado à Vercel: **cada push na branch `main` publica o site automaticamente**.
Para publicar manualmente sem passar pelo GitHub:

```bash
vercel deploy --prod
```

O `.vercelignore` impede que os arquivos de trabalho (scripts Python e a fonte) sejam publicados no site.
