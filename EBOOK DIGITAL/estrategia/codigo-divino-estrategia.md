# Estratégia de venda — Código Divino

> Primeira versão, feita a partir do conteúdo do ebook. As premissas marcadas com ⚠️ precisam ser confirmadas por você.

## 1. Produto
- **Ebook:** *Código Divino — 13 códigos bíblicos para fortalecer a sua fé, um dia de cada vez* (PDF A5, 47 páginas, com páginas de diário).
- **Bônus forte:** o **app Código Divino**, que funciona no celular, salva as anotações e marca o progresso dos 13 dias. Ele já existe em `ebooks/codigo-divino/app/`.
- **Diferencial:** linguagem do dia a dia, prática diária de 10 minutos, tom responsável (sem "fórmula mágica" e com aviso de saúde mental).

## 2. Avatar (cliente ideal)
**Márcia, 38–60 anos**, cristã (evangélica ou católica), vai à igreja mas sente a fé "morna" na correria. Mora em cidade média, usa muito o WhatsApp, o Instagram e o Facebook, e assiste a pregações no YouTube.
- **Dores:** ansiedade, preocupações com dinheiro e família, mágoas antigas, não consegue manter a leitura da Bíblia.
- **Desejos:** paz interior, constância com Deus, um "roteiro simples" para o dia.
- **Objeções:** "não tenho tempo", "já comecei devocional e parei", "é caro?", "é de qual denominação?".
- **Público secundário:** grupos de célula, ministérios de mulheres e líderes que compram para presentear.

## 3. Promessa
**"Em 13 dias, 10 minutos por dia, você volta a ter uma rotina com Deus — com versículo, prática e oração prontos."**
(A promessa é sobre rotina e constância, não sobre milagre ou dinheiro. Isso evita problemas com as políticas de anúncio.)

## 4. Oferta
| Item | Valor de ancoragem |
|---|---|
| Ebook Código Divino (PDF) | R$ 47 |
| Bônus 1 — App Código Divino (anotações e progresso) | R$ 37 |
| Bônus 2 — Diário de 13 dias para imprimir (já vem dentro do ebook) | R$ 17 |
| Bônus 3 — Plano de leitura: 31 dias de Provérbios (a criar) | R$ 17 |
| **Total** | **R$ 118** |
| **Preço de lançamento** ⚠️ | **R$ 19,90** (depois R$ 27) |

- **Order bump (R$ 9,90):** "Kit para grupo/célula" — guia de 13 encontros com perguntas para discussão (a criar).
- **Upsell (R$ 37–47):** versão física impressa sob demanda, ou um 2º devocional (ex.: "Código Divino para Casais").
- **Garantia:** 7 dias incondicional (o CDC já exige no digital, então use como argumento de segurança).

## 5. Plataforma
**Recomendação: Kiwify** ⚠️ para começar (checkout simples, Pix, cadastro rápido). Se quiser afiliados com força (líderes e influenciadores cristãos divulgando), considere a **Hotmart**. Confira as taxas atuais no site de cada uma.
Entrega: PDF + link do app (publicado no GitHub Pages ou Netlify; protegido por link não divulgado).

## 6. Funil
1. **Atração:** Reels e TikTok com um versículo + reflexão de 30 s (cada código rende 3–5 vídeos) e anúncios no Meta.
2. **Captura (opcional):** isca "Código da Gratidão grátis" (1 capítulo em PDF) em troca do WhatsApp ou e-mail.
3. **Venda:** página de vendas → checkout com order bump.
4. **Pós-venda:** boas-vindas no WhatsApp, lembrete no dia 7, pedido de depoimento no dia 14, oferta do próximo devocional.

## 7. Canais e orçamento inicial
| Canal | Ação | Investimento |
|---|---|---|
| Instagram + Facebook (orgânico) | 1 Reel por dia, 3 carrosséis por semana, stories com caixinha de oração | tempo |
| TikTok / YouTube Shorts | os mesmos vídeos | tempo |
| WhatsApp | lista de contatos e grupos (só quem autorizar), status diário com versículo | tempo |
| Meta Ads | campanha de vendas, 3–5 criativos | R$ 30/dia por 7 dias = R$ 210 ⚠️ |
| Parcerias | enviar cortesia para 10 líderes de célula ou ministério de mulheres, com cupom | R$ 0 |

## 8. Metas (contas)
- Preço R$ 19,90 − taxa da plataforma (estimativa de ~10%) ≈ **R$ 17,90 líquido** por venda ⚠️
- Com order bump em 30% das vendas: + R$ 9,90 × 0,3 ≈ R$ 2,70 líquido → **receita líquida média ≈ R$ 20,60**
- **CPA máximo (empate):** R$ 20,60 · **CPA alvo (lucro):** ≤ R$ 12
- **ROAS mínimo:** ≈ 1,0 para empatar · alvo ≥ 1,7
- **Conversão da página:** meta de 2% (100 visitas → 2 vendas)
- Teste de 7 dias com R$ 210: sucesso = **≥ 17 vendas** (CPA ≤ R$ 12)

## 9. Cronograma (4 semanas)
| Semana | Entregas |
|---|---|
| 1 | Revisar o ebook (nome do autor, capa final no Canva), publicar o app, cadastrar o produto na plataforma |
| 2 | Página de vendas, pixel do Meta, 15 vídeos gravados, isca "Código da Gratidão" |
| 3 | Aquecimento orgânico + teste de anúncios (R$ 30/dia) |
| 4 | Lançamento com preço promocional, relatório de vendas, escalar os criativos vencedores |

## 10. Pendências antes de vender
- [ ] Definir o **nome do autor/marca** (hoje está "Código Divino" — editar `AUTOR` em `gerar_ebook.py`)
- [ ] Capa final (o PDF tem capa tipográfica; dá para fazer um mockup 3D no Canva para a página de vendas)
- [ ] Publicar o app e incluir o link na entrega. Para virar app instalável, faltam os arquivos `manifest.webmanifest`, `icon-192.png` e `sw.js`
- [ ] Criar os bônus 3 e o order bump (o agente `criador-ebooks` pode escrever)
- [ ] Escolher a plataforma e o preço final
