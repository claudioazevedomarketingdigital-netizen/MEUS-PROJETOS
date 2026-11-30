# Código Divino — ebook

Devocional de 13 dias criado a partir do app Código Divino.

| Arquivo | O que é |
|---|---|
| `ebook-codigo-divino.pdf` | **Ebook final para vender** (A5, 47 páginas, com capa, sumário, 13 códigos e páginas de diário) |
| `ebook-codigo-divino.html` | Mesmo ebook em HTML (abre no navegador) |
| `ebook-codigo-divino.md` | Texto em Markdown (para editar, colar no Canva/Word ou publicar na Amazon KDP) |
| `app/index.html` | App original (bônus para os compradores) |
| `gerar_ebook.py` / `gerar_pdf.js` | Scripts que geram o ebook a partir do app |

## Como atualizar o ebook
O texto dos códigos vem do app (`app/index.html`). O título, a autoria, as boas-vindas e os próximos passos ficam no topo de `gerar_ebook.py`. Depois de editar:
```bash
python3 gerar_ebook.py && node gerar_pdf.js
```

Estratégia de venda: [`../../estrategia/codigo-divino-estrategia.md`](../../estrategia/codigo-divino-estrategia.md)
