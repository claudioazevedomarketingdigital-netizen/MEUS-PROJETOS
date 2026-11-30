# EBOOK DIGITAL

Central para criar, divulgar e vender ebooks digitais, com agentes e skills do Claude Code.

## Como usar
Abra o Claude Code neste repositório e peça, por exemplo:
- "Quero vender um ebook sobre ___. Por onde começo?" → skill **vender-ebook** (processo completo)
- "Monte a estratégia do ebook ___" → agente **estrategista-ebooks**
- "Escreva o ebook ___" → agente **criador-ebooks**
- "Crie a campanha de Instagram e Meta Ads" → agente **criador-campanhas**
- "Analise minhas vendas" (coloque o CSV em `dados-vendas/`) → agente **analista-vendas**
- "Me ensine o que é ROAS / como anunciar no Meta" → agente **mentor-marketing**

## Pastas
| Pasta | O que guardar |
|---|---|
| `estrategia/` | avatar, oferta, preço, funil, cronograma |
| `ebooks/` | os ebooks (capítulos e versão final) |
| `campanhas/` | anúncios, roteiros, e-mails, WhatsApp, página de vendas |
| `dados-vendas/` | CSV exportado da Hotmart, Kiwify, Eduzz, Amazon KDP… |
| `relatorios/` | relatórios de vendas e diagnósticos |
| `aulas/` | material de estudo de marketing digital |

## Agentes (`.claude/agents/`)
| Agente | Função |
|---|---|
| estrategista-ebooks | nicho, avatar, oferta, preço, plataforma, funil, metas |
| criador-ebooks | escreve o ebook e iscas digitais |
| criador-campanhas | anúncios, vídeos curtos, posts, e-mails, WhatsApp, página de vendas |
| analista-vendas | relatórios de vendas, CPA, ROAS, canais |
| mentor-marketing | ensina marketing digital passo a passo |

## Skills (`.claude/skills/`)
`vender-ebook` · `estrategia-ebook` · `criar-ebook` · `campanha-ebook` · `relatorio-vendas` · `ensinar-marketing`

## Relatório de vendas pelo terminal
```bash
python3 .claude/skills/relatorio-vendas/scripts/relatorio_vendas.py "EBOOK DIGITAL/dados-vendas/vendas.csv" --gasto 500 --saida "EBOOK DIGITAL/relatorios/relatorio.md"
```
