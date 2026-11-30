#!/usr/bin/env python3
"""Gera relatório de vendas de ebooks (Markdown) a partir de CSV exportado
da Hotmart, Kiwify, Eduzz, Monetizze, Amazon KDP ou planilha própria.

Uso:
  python3 relatorio_vendas.py vendas.csv [--gasto 500] [--saida relatorio.md]
Somente biblioteca padrão do Python.
"""
import argparse
import csv
import io
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime

CANDIDATAS = {
    "data": ["data da transacao", "data de aprovacao", "data da venda", "data do pedido",
             "data de criacao", "data", "date", "created at", "order date", "approved date"],
    "valor": ["valor liquido", "valor pago", "valor da venda", "valor total", "preco total",
              "faturamento", "valor", "preco", "price", "amount", "total", "royalty"],
    "status": ["status da transacao", "status da venda", "status do pedido", "status", "situacao"],
    "produto": ["nome do produto", "produto", "product name", "product", "titulo", "title"],
    "origem": ["utm_source", "utm source", "src", "sck", "origem", "source", "canal", "fonte"],
    "campanha": ["utm_campaign", "utm campaign", "campanha", "campaign"],
    "pagamento": ["metodo de pagamento", "forma de pagamento", "tipo de pagamento",
                  "pagamento", "payment method", "payment"],
}

APROVADO = ["aprovad", "complet", "pago", "paid", "approved", "complete", "concluid", "liberad"]
REEMBOLSO = ["reembols", "refund", "chargeback", "estorn", "devolv", "cancelad", "cancel"]


def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s.strip().lower().replace("_", " "))


def achar_coluna(cabecalho, chave, forcada=None):
    if forcada:
        for c in cabecalho:
            if norm(c) == norm(forcada):
                return c
        sys.exit(f"Coluna '{forcada}' não encontrada. Colunas: {cabecalho}")
    normal = {norm(c): c for c in cabecalho}
    for cand in CANDIDATAS[chave]:  # match exato primeiro
        if norm(cand) in normal:
            return normal[norm(cand)]
    for cand in CANDIDATAS[chave]:  # depois "contém"
        for n, c in normal.items():
            if norm(cand) in n:
                return c
    return None


def para_numero(v):
    if v is None:
        return None
    s = re.sub(r"[^\d,.\-]", "", str(v))
    if not s or s in "-.,":
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def para_data(v):
    if not v:
        return None
    v = str(v).strip()[:19]
    for fmt in ("%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y", "%Y-%m-%d %H:%M:%S",
                "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d", "%m/%d/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(v[:len(datetime.now().strftime(fmt))], fmt).date()
        except ValueError:
            continue
    return None


def classificar(status):
    if status is None:
        return "aprovada"
    s = norm(status)
    if any(k in s for k in REEMBOLSO):
        return "reembolso"
    if any(k in s for k in APROVADO):
        return "aprovada"
    return "outra"


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_csv(caminho):
    with open(caminho, "rb") as f:
        bruto = f.read()
    for enc in ("utf-8-sig", "latin-1"):
        try:
            texto = bruto.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    try:
        dialeto = csv.Sniffer().sniff(texto[:5000], delimiters=";,\t")
        sep = dialeto.delimiter
    except csv.Error:
        sep = ";" if texto.count(";") > texto.count(",") else ","
    return list(csv.DictReader(io.StringIO(texto), delimiter=sep))


def tabela(titulo, grupos, total_fat):
    linhas = [f"\n### {titulo}\n", "| Item | Vendas | Faturamento | % do total |", "|---|---:|---:|---:|"]
    for k, (n, fat) in sorted(grupos.items(), key=lambda kv: -kv[1][1]):
        pct = (fat / total_fat * 100) if total_fat else 0
        linhas.append(f"| {k} | {n} | {brl(fat)} | {pct:.1f}% |")
    return "\n".join(linhas)


def main():
    p = argparse.ArgumentParser(description="Relatório de vendas de ebooks")
    p.add_argument("csv")
    p.add_argument("--gasto", type=float, default=None, help="gasto em anúncios no período (R$)")
    p.add_argument("--saida", help="arquivo .md de saída (padrão: imprime na tela)")
    for c in CANDIDATAS:
        p.add_argument(f"--col-{c}", dest=f"col_{c}")
    a = p.parse_args()

    linhas = ler_csv(a.csv)
    if not linhas:
        sys.exit("CSV vazio.")
    cab = list(linhas[0].keys())
    cols = {c: achar_coluna(cab, c, getattr(a, f"col_{c}")) for c in CANDIDATAS}
    if not cols["valor"]:
        sys.exit(f"Não encontrei a coluna de valor. Use --col-valor. Colunas: {cab}")

    aprov, reemb, outras = [], [], 0
    for r in linhas:
        val = para_numero(r.get(cols["valor"]))
        if val is None:
            continue
        tipo = classificar(r.get(cols["status"]) if cols["status"] else None)
        if tipo == "aprovada":
            aprov.append((r, val))
        elif tipo == "reembolso":
            reemb.append((r, val))
        else:
            outras += 1

    fat = sum(v for _, v in aprov)
    n = len(aprov)
    ticket = fat / n if n else 0
    val_reemb = sum(v for _, v in reemb)
    taxa_reemb = len(reemb) / (n + len(reemb)) * 100 if (n + len(reemb)) else 0

    datas = [para_data(r.get(cols["data"])) for r, _ in aprov] if cols["data"] else []
    datas_ok = [d for d in datas if d]
    periodo = f"{min(datas_ok):%d/%m/%Y} a {max(datas_ok):%d/%m/%Y}" if datas_ok else "não identificado"

    out = [f"# Relatório de vendas — {datetime.now():%d/%m/%Y}",
           f"\nArquivo: `{a.csv}` · Período: **{periodo}**",
           "\n## Resumo",
           "| Métrica | Valor |", "|---|---:|",
           f"| Vendas aprovadas | {n} |",
           f"| Faturamento (aprovadas) | {brl(fat)} |",
           f"| Ticket médio | {brl(ticket)} |",
           f"| Reembolsos/chargebacks | {len(reemb)} ({brl(val_reemb)}) |",
           f"| Taxa de reembolso | {taxa_reemb:.1f}% |",
           f"| Outros status (pendente, boleto, recusado…) | {outras} |"]

    if a.gasto is not None:
        liquido = fat - val_reemb
        cpa = a.gasto / n if n else 0
        roas = liquido / a.gasto if a.gasto else 0
        out += [f"| Gasto em anúncios | {brl(a.gasto)} |",
                f"| CPA (custo por venda) | {brl(cpa)} |",
                f"| ROAS (fat. − reembolsos ÷ gasto) | {roas:.2f} |",
                f"| Resultado (fat. − reembolsos − gasto) | {brl(liquido - a.gasto)} |"]
    out.append("\n_Valores conforme a coluna de valor do arquivo "
               f"(`{cols['valor']}`); se for valor bruto, as taxas da plataforma não foram descontadas._")

    out.append("\n## Detalhamento")

    def agrupar(col, chave_fn=None):
        g = defaultdict(lambda: [0, 0.0])
        for r, v in aprov:
            k = chave_fn(r) if chave_fn else (r.get(col) or "").strip() or "(sem informação)"
            g[k][0] += 1
            g[k][1] += v
        return g

    if datas_ok:
        g = agrupar(None, lambda r: (lambda d: d.strftime("%Y-%m-%d") if d else "(sem data)")(para_data(r.get(cols["data"]))))
        out.append("\n### Vendas por dia\n")
        out += ["| Dia | Vendas | Faturamento |", "|---|---:|---:|"]
        for k in sorted(g):
            out.append(f"| {k} | {g[k][0]} | {brl(g[k][1])} |")
    for chave, titulo in [("produto", "Por produto"), ("origem", "Por canal / origem (UTM)"),
                          ("campanha", "Por campanha"), ("pagamento", "Por forma de pagamento")]:
        if cols[chave]:
            out.append(tabela(titulo, agrupar(cols[chave]), fat))
        elif chave == "origem":
            out.append("\n### Por canal / origem\n\nSem coluna de UTM/origem no arquivo — "
                       "use UTMs nos links para saber qual canal vende.")

    out.append("\n## Colunas reconhecidas\n")
    out += [f"- {k}: `{v}`" if v else f"- {k}: _não encontrada_" for k, v in cols.items()]
    out.append("\n## Diagnóstico e próximos passos\n\n_(preencher com a análise)_\n")

    texto = "\n".join(out)
    if a.saida:
        with open(a.saida, "w", encoding="utf-8") as f:
            f.write(texto)
        print(f"Relatório salvo em {a.saida}")
    else:
        print(texto)


if __name__ == "__main__":
    main()
