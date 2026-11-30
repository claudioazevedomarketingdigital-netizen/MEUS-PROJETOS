---
name: criar-ebook
description: Como escrever e montar um ebook digital que vende — título, sumário, estrutura de capítulos, tom, checklist de qualidade, briefing de capa e geração do arquivo final (Markdown/HTML/PDF). Use ao criar um ebook, uma isca digital ou revisar um ebook existente.
---

# Criar um ebook

Pasta: `EBOOK DIGITAL/ebooks/<nome-do-ebook>/` (nome em minúsculas, com hífens).

## Passo 1 — Título
Gere 10 opções e recomende 1. Fórmulas:
- "[Resultado] em [tempo]: o método para [avatar]"
- "O guia [prático/definitivo] de [tema] para [avatar]"
- "[Número] [coisas] para [resultado] sem [obstáculo]"
Subtítulo explica a promessa.

## Passo 2 — Sumário (`00-sumario.md`)
- Ebook de entrada: 5–8 capítulos, 25–60 páginas. Isca: 5–15 páginas.
- Ordem lógica de transformação: diagnóstico → fundamentos → método passo a passo → erros comuns → plano de ação.
- Mostre o sumário ao usuário antes de escrever tudo.

## Passo 3 — Capítulos (`NN-titulo.md`)
Modelo de cada capítulo:
```
# Capítulo N — Título
> Gancho: uma pergunta, história ou dado que prende.
## O problema
## O passo a passo
## Exemplo prático
## Exercício / Sua ação agora
## Resumo do capítulo (3 bullets)
```
Introdução: quem é o autor, para quem é, o que o leitor vai conseguir, como usar o ebook.
Conclusão: recapitulação, próximo passo, CTA (produto seguinte, Instagram, avaliação).

## Passo 4 — Revisão (checklist)
- [ ] Promessa da capa cumprida
- [ ] Cada capítulo tem ação prática
- [ ] Sem erros de português; frases curtas
- [ ] Sem afirmações não comprovadas; fontes citadas
- [ ] CTA final presente
- [ ] Página de direitos autorais e aviso legal

## Passo 5 — Arquivo final
Junte em `ebook-completo.md`:
```bash
cat 00-*.md 01-*.md 0[2-9]-*.md [1-9][0-9]-*.md > ebook-completo.md
```
Para PDF, use a skill `pdf` (ou pandoc se disponível). Sugira ao usuário diagramar no Canva se quiser visual profissional.

## Passo 6 — Briefing de capa (`capa-briefing.md`)
Título legível em miniatura, 1 imagem central, 2–3 cores, mockup 3D para a página de vendas. Tamanho: 1600×2560 px (KDP) ou A4 vertical.
