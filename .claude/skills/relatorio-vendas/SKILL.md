---
name: relatorio-vendas
description: Gera e interpreta relatórios de vendas de ebooks a partir de CSV exportado da Hotmart, Kiwify, Eduzz, Monetizze, Amazon KDP ou planilha própria — faturamento, ticket médio, reembolsos, vendas por dia/produto/canal/UTM/pagamento, CPA e ROAS. Use quando o usuário quiser ver, analisar ou comparar vendas.
---

# Relatório de vendas

## 1. Obter os dados
Peça ao usuário para exportar as vendas em CSV e colocar em `EBOOK DIGITAL/dados-vendas/`:
- **Hotmart**: Vendas → Histórico de vendas → Exportar
- **Kiwify**: Vendas → Exportar
- **Eduzz / Monetizze**: Relatórios de vendas → Exportar CSV
- **Amazon KDP**: Relatórios → Pagamentos/Vendas → baixar
(Os menus mudam; se não achar, consultar a central de ajuda da plataforma.)
Planilha própria: colunas mínimas `data, produto, valor, status` (opcionais: `pagamento, utm_source, utm_campaign`).

## 2. Rodar o script
```bash
python3 .claude/skills/relatorio-vendas/scripts/relatorio_vendas.py "EBOOK DIGITAL/dados-vendas/vendas.csv" \
  --gasto 500 --saida "EBOOK DIGITAL/relatorios/relatorio-AAAA-MM-DD.md"
```
- `--gasto`: total investido em anúncios no período (opcional, habilita CPA/ROAS/lucro).
- O script detecta automaticamente colunas em português/inglês, separador `;` ou `,`, e valores no formato `1.234,56`.
- Se não reconhecer uma coluna, use `--col-valor`, `--col-data`, `--col-status`, `--col-produto`, `--col-origem`.

## 3. Interpretar (escreva abaixo das tabelas)
- **Resumo executivo**: 3 linhas.
- **Canais**: qual UTM/origem trouxe mais vendas e com qual custo.
- **Reembolsos** > 10%: revisar promessa/qualidade do ebook.
- **CPA > CPA máximo**: trocar criativo/público antes de aumentar orçamento.
- **ROAS bom e estável por 3+ dias**: escalar 20–30%.
- **Próximos passos**: 3 ações concretas para a semana.

Nunca coloque nome, e-mail, CPF ou telefone de compradores no relatório.
