---
name: vender-ebook
description: Processo completo para vender um ebook digital — da ideia ao relatório de vendas. Use quando o usuário quiser vender um ebook, lançar um infoproduto ou não souber por onde começar. Coordena os agentes estrategista-ebooks, criador-ebooks, criador-campanhas, analista-vendas e mentor-marketing.
---

# Vender um ebook digital — processo completo

Todo o trabalho fica em `EBOOK DIGITAL/`:

| Pasta | Conteúdo | Agente |
|---|---|---|
| `estrategia/` | avatar, oferta, preço, funil, cronograma | `estrategista-ebooks` |
| `ebooks/` | o ebook (capítulos, versão final) | `criador-ebooks` |
| `campanhas/` | anúncios, roteiros, e-mails, WhatsApp, página | `criador-campanhas` |
| `dados-vendas/` | CSV exportado das plataformas | — |
| `relatorios/` | relatórios e diagnósticos | `analista-vendas` |
| `aulas/` | material de estudo | `mentor-marketing` |

## As 6 etapas

1. **Estratégia** (skill `estrategia-ebook`) — validar o tema, definir avatar, promessa, preço e plataforma.
2. **Criação** (skill `criar-ebook`) — sumário → capítulos → revisão → arquivo final + capa (briefing).
3. **Estrutura de venda** — cadastrar o produto na plataforma (Hotmart/Kiwify/Eduzz), página de vendas, checkout, order bump, pixel do Meta e Google, UTMs.
4. **Campanhas** (skill `campanha-ebook`) — orgânico (Instagram, TikTok, YouTube, WhatsApp) + pago (Meta Ads, Google, TikTok Ads) + e-mail.
5. **Lançamento e teste** — 7 a 14 dias de teste com orçamento pequeno; medir CPA e conversão da página.
6. **Análise e otimização** (skill `relatorio-vendas`) — exportar CSV para `dados-vendas/`, gerar relatório, escalar o que funciona, pausar o que não funciona. Repetir semanalmente.

Em qualquer etapa, se o usuário quiser **aprender** o porquê, use a skill `ensinar-marketing`.

## Como conduzir
- Descubra em que etapa o usuário está (veja o que já existe nas pastas) e continue dali.
- Ao final de cada etapa, mostre o que foi salvo e qual é a próxima etapa.
- Delegue para o agente da etapa quando o trabalho for grande (escrever o ebook inteiro, criar campanha completa).
