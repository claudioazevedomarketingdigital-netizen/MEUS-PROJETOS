#!/usr/bin/env python3
"""Gera o ebook "Código Divino" (Markdown + HTML pronto para PDF) a partir
do conteúdo do app (app/index.html). Rode de dentro desta pasta:

    python3 gerar_ebook.py
    node gerar_pdf.js        # gera ebook-codigo-divino.pdf

Para mudar o texto dos códigos, edite o app e rode de novo.
"""
import html
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ANO = 2026

TITULO = "Código Divino"
SUBTITULO = "13 códigos bíblicos para fortalecer a sua fé, um dia de cada vez"
AUTOR = "Código Divino"  # troque pelo nome do autor/marca

BOAS_VINDAS = [
    "Que bom que você está aqui.",
    "Este devocional nasceu de uma ideia simples: a Bíblia não foi escrita só para ser lida, mas para ser vivida. "
    "Nas próximas páginas você vai encontrar 13 códigos — princípios bíblicos que, quando saem do papel e entram na rotina, "
    "mudam a forma como a gente enfrenta a vida.",
    "Não é preciso ser teólogo nem ter muito tempo. Bastam uns dez minutos por dia, um coração aberto e disposição para dar "
    "um pequeno passo prático. Cada código traz um versículo, uma reflexão em linguagem do dia a dia, uma ação para hoje, "
    "uma afirmação, uma oração e um espaço para você escrever o que Deus falar ao seu coração.",
    "Você pode fazer um código por dia, durante 13 dias, ou ficar mais tempo em um código que tocar mais fundo. "
    "O importante não é a velocidade, é a constância.",
    "Pegue uma caneta, separe um cantinho tranquilo e vamos começar.",
]

PROXIMOS_PASSOS = [
    "Volte aos códigos sempre que precisar. Muitos leitores relêem o Código do Deserto nas fases difíceis "
    "e o Código da Gratidão nas noites em que tudo parece pesado.",
    "Recomece a jornada depois de alguns meses e compare as suas anotações: você vai perceber o quanto cresceu.",
    "Faça a jornada com alguém — cônjuge, amigo, célula, grupo da igreja — e conversem sobre um código por semana.",
    "Se este devocional abençoou você, presenteie alguém que esteja precisando de uma palavra de esperança.",
]


def ler_dados():
    fonte = (AQUI / "app" / "index.html").read_text(encoding="utf-8")
    m = re.search(r"const DATA = (\{.*?\});\n", fonte, re.S)
    if not m:
        raise SystemExit("Não encontrei 'const DATA = {...};' em app/index.html")
    return json.loads(m.group(1))


def pad(n):
    return f"{n:02d}"


# ---------------------------------------------------------------- Markdown
def gerar_markdown(d):
    L = [f"# {TITULO}", f"### {SUBTITULO}", "", f"© {ANO} {AUTOR}. Todos os direitos reservados.", ""]
    L += ["## Sumário", "", "- Boas-vindas", "- Como usar este devocional"]
    L += [f"- Código {pad(i)} — {c['nome']}" for i, c in enumerate(d["codes"], 1)]
    L += ["- Oração final", "- Minha jornada de 13 dias", "- Próximos passos", ""]
    L += ["## Boas-vindas", ""] + [p + "\n" for p in BOAS_VINDAS]
    L += ["## Como usar este devocional", ""]
    L += [f"{s['n']}. **{s['t']}** — {s['d']}" for s in d["como"]] + [""]
    for i, c in enumerate(d["codes"], 1):
        L += [f"## Código {pad(i)} — {c['titulo']}", "",
              f"> “{c['verso']}”  ", f"> — *{c['ref']}*", "", "### Para refletir", ""]
        L += [p + "\n" for p in c["refletir"]]
        L += ["### Na prática", "", c["pratica"], "",
              "### Afirmação", "", f"**“{c['afirmacao']}”**", "",
              "### Oração", "", f"*{c['oracao']}*", "",
              "### Meu momento com Deus", "",
              "**O que Deus falou ao meu coração hoje?**", "", "_" * 60, "", "_" * 60, "",
              "**Como vou colocar isso em prática?**", "", "_" * 60, "", "_" * 60, "",
              f"Meta do dia: **{c['meta']}** ☐", ""]
    L += ["## Oração final", ""] + [f"*{p}*\n" for p in d["final"]]
    L += ["## Minha jornada de 13 dias", "", "| Dia | Código | Meta | Feito |", "|---|---|---|---|"]
    L += [f"| {i} | {c['nome']} | {c['meta']} | ☐ |" for i, c in enumerate(d["codes"], 1)]
    L += ["", "## Próximos passos", ""] + [f"- {p}" for p in PROXIMOS_PASSOS]
    L += ["", "---", "",
          "*Citações bíblicas: João Ferreira de Almeida (domínio público). Conteúdo devocional; não substitui "
          "acompanhamento médico, psicológico ou pastoral. Se estiver passando por um momento difícil, procure ajuda. "
          "O CVV atende gratuitamente pelo telefone 188, 24 horas por dia.*", ""]
    return "\n".join(L)


# ---------------------------------------------------------------- HTML
CSS = """
@page{size:A5;margin:16mm 14mm 18mm}
@page:first{margin:0}
:root{--navy:#0F2A43;--navy2:#173F63;--gold:#C8963E;--goldl:#E3BE7B;--cream:#FBF7EE;--cream2:#F2EADA;--ink:#1F2B38;--muted:#5d6672}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Lora',Georgia,serif;color:var(--ink);font-size:10.6pt;line-height:1.6;background:#fff}
.lab{font-family:'Poppins',sans-serif;font-size:7.5pt;letter-spacing:.2em;text-transform:uppercase;color:var(--gold);font-weight:600}
h1,h2,h3{color:var(--navy);line-height:1.2}
h2{font-size:19pt;margin:4pt 0 12pt}
h3{font-family:'Poppins',sans-serif;font-size:8pt;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);margin:14pt 0 5pt}
p{margin-bottom:8pt;text-align:justify;hyphens:auto}
.page{page-break-before:always}
/* capa */
.capa{width:148mm;height:210mm;background:radial-gradient(ellipse at 70% 0,var(--navy2),var(--navy) 70%);color:var(--cream);
  display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:22mm 16mm;position:relative;overflow:hidden}
.capa:before{content:"";position:absolute;inset:9mm;border:1px solid rgba(200,150,62,.6);border-radius:4mm}
.capa .sym{width:30mm;height:30mm;margin-bottom:10mm}
.capa h1{color:var(--cream);font-size:34pt;font-weight:700;letter-spacing:.02em}
.capa .sub{font-style:italic;font-size:12pt;color:var(--goldl);margin:6mm 0 10mm;max-width:100mm}
.capa .tag{font-family:'Poppins',sans-serif;font-size:8pt;letter-spacing:.3em;text-transform:uppercase;color:var(--goldl)}
.capa .aut{position:absolute;bottom:17mm;font-family:'Poppins',sans-serif;font-size:8pt;letter-spacing:.25em;text-transform:uppercase;opacity:.85}
/* rosto e sumário */
.rosto{text-align:center;padding-top:40mm}
.rosto h1{font-size:26pt}.rosto .sub{font-style:italic;color:var(--muted);margin:5mm 0 30mm}
.legal{font-size:7.5pt;color:var(--muted);text-align:center;line-height:1.5}
.toc{list-style:none;margin-top:8pt}
.toc li{display:flex;align-items:baseline;gap:6pt;padding:2.6pt 0;font-size:10pt;border-bottom:1px dotted rgba(15,42,67,.25)}
.toc .n{font-family:'Poppins';font-size:8pt;color:var(--gold);font-weight:600;width:18pt}
.toc a{color:var(--navy);text-decoration:none;flex:1}
/* passos */
.passo{display:flex;gap:10pt;margin:10pt 0}
.passo i{font-style:normal;flex:none;width:20pt;height:20pt;border-radius:50%;background:var(--navy);color:var(--goldl);font-family:'Poppins';font-weight:600;display:flex;align-items:center;justify-content:center;font-size:9pt}
.passo span{display:block;color:var(--muted);font-size:9.5pt}
/* código */
.abre{background:radial-gradient(ellipse at 70% 0,var(--navy2),var(--navy));color:var(--cream);border-radius:4mm;padding:9mm 8mm;margin-bottom:10pt;border:1px solid rgba(200,150,62,.5)}
.abre .num{font-family:'Poppins';font-size:30pt;font-weight:600;color:var(--gold);line-height:1}
.abre h2{color:var(--cream);margin:4pt 0 0}
.verso{border-left:3pt solid var(--gold);background:var(--cream2);padding:9pt 12pt;border-radius:0 3mm 3mm 0;font-style:italic;font-size:11.5pt;margin:4pt 0 6pt}
.verso b{display:block;font-style:normal;font-family:'Poppins';font-size:7.5pt;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin-top:4pt}
.box{border:1px solid rgba(15,42,67,.2);border-radius:3mm;padding:9pt 11pt;margin-top:10pt;page-break-inside:avoid}
.box h3{margin-top:0}
.afirm{background:var(--navy);color:var(--cream);font-style:italic;border:0}
.afirm h3{color:var(--goldl)}
.oracao{font-style:italic;color:var(--muted);margin-top:10pt;page-break-inside:avoid}
/* diário */
.diario{background:var(--cream);border:1px solid rgba(200,150,62,.5);border-radius:4mm;padding:8mm 7mm}
.diario h2{font-size:15pt;margin-bottom:2pt}
.diario label{display:block;font-weight:600;color:var(--navy);margin:12pt 0 2pt;font-size:10pt}
.linha{border-bottom:1px solid rgba(15,42,67,.25);height:21pt}
.meta{margin-top:14pt;font-family:'Poppins';font-size:8.5pt;color:var(--navy);display:flex;align-items:center;gap:6pt}
.meta .ck{width:11pt;height:11pt;border:1.5pt solid var(--navy);border-radius:2pt}
/* final, tabela */
.final{text-align:center;background:radial-gradient(ellipse at 70% 0,var(--navy2),var(--navy));color:var(--cream);border-radius:4mm;padding:14mm 10mm}
.final p{text-align:center;font-style:italic;font-size:11.5pt;margin:9pt 0}
table{width:100%;border-collapse:collapse;font-size:9pt;margin-top:8pt}
th{font-family:'Poppins';font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);text-align:left;border-bottom:1.5pt solid var(--navy);padding:5pt 4pt}
td{border-bottom:1px solid rgba(15,42,67,.15);padding:6pt 4pt}
td.ck:after{content:"";display:inline-block;width:10pt;height:10pt;border:1.3pt solid var(--navy);border-radius:2pt}
ul.passos{margin:6pt 0 0 14pt}ul.passos li{margin-bottom:7pt}
.aviso{margin-top:16pt;font-size:8pt;color:var(--muted);border-top:1px solid rgba(15,42,67,.2);padding-top:8pt}
"""

SIMBOLO = """<svg class="sym" viewBox="0 0 100 100" fill="none" stroke="#C8963E" stroke-width="2.2">
<circle cx="50" cy="50" r="46" opacity=".5"/><circle cx="50" cy="50" r="38"/>
<path d="M50 20v60M30 42h40"/><path d="M50 12v6M50 82v6M12 50h6M82 50h6" opacity=".6"/></svg>"""


def e(t):
    return html.escape(str(t), quote=False)


def gerar_html(d):
    codes = d["codes"]
    P = []
    P.append(f'<section class="capa">{SIMBOLO}<div class="tag">Devocional de 13 dias</div>'
             f'<h1>{e(TITULO)}</h1><div class="sub">{e(SUBTITULO)}</div>'
             f'<div class="tag">Leia · Pratique · Ore · Anote</div><div class="aut">{e(AUTOR)}</div></section>')
    P.append(f'<section class="page rosto"><div class="lab">Devocional</div><h1>{e(TITULO)}</h1>'
             f'<div class="sub">{e(SUBTITULO)}</div>'
             f'<p class="legal">© {ANO} {e(AUTOR)}. Todos os direitos reservados.<br>'
             'Este ebook é para uso pessoal. É proibido copiar, compartilhar ou revender, no todo ou em parte, '
             'sem autorização (Lei 9.610/98).<br><br>Citações bíblicas: tradução João Ferreira de Almeida (domínio público).</p></section>')
    toc = [("boas-vindas", "", "Boas-vindas"), ("como-usar", "", "Como usar este devocional")]
    toc += [(f"codigo-{i}", pad(i), c["titulo"]) for i, c in enumerate(codes, 1)]
    toc += [("oracao-final", "", "Oração final"), ("jornada", "", "Minha jornada de 13 dias"), ("proximos", "", "Próximos passos")]
    P.append('<section class="page"><div class="lab">Conteúdo</div><h2>Sumário</h2><ul class="toc">'
             + "".join(f'<li><span class="n">{n}</span><a href="#{a}">{e(t)}</a></li>' for a, n, t in toc)
             + "</ul></section>")
    P.append('<section class="page" id="boas-vindas"><div class="lab">Antes de começar</div><h2>Boas-vindas</h2>'
             + "".join(f"<p>{e(p)}</p>" for p in BOAS_VINDAS) + "</section>")
    P.append('<section class="page" id="como-usar"><div class="lab">Passo a passo</div><h2>Como usar este devocional</h2>'
             + "".join(f'<div class="passo"><i>{e(s["n"])}</i><div><b style="color:var(--navy)">{e(s["t"])}</b>'
                       f'<span>{e(s["d"])}</span></div></div>' for s in d["como"])
             + '<p style="margin-top:14pt">No fim de cada código há uma página <b>“Meu momento com Deus”</b>. '
               'Se estiver lendo no celular ou no computador, use um caderno; se imprimir, escreva direto nas linhas.</p></section>')
    for i, c in enumerate(codes, 1):
        P.append(f'<section class="page" id="codigo-{i}"><div class="abre"><div class="lab" style="color:var(--goldl)">Código</div>'
                 f'<div class="num">{pad(i)}</div><h2>{e(c["titulo"])}</h2></div>'
                 f'<div class="verso">“{e(c["verso"])}”<b>{e(c["ref"])}</b></div>'
                 '<h3>Para refletir</h3>' + "".join(f"<p>{e(p)}</p>" for p in c["refletir"])
                 + f'<div class="box"><h3>Na prática</h3>{e(c["pratica"])}</div>'
                 f'<div class="box afirm"><h3>Afirmação</h3>“{e(c["afirmacao"])}”</div>'
                 f'<div class="oracao"><h3>Oração</h3>{e(c["oracao"])}</div></section>')
        linhas = '<div class="linha"></div>' * 6
        P.append(f'<section class="page"><div class="diario"><div class="lab">Código {pad(i)} · {e(c["nome"])}</div>'
                 f'<h2>Meu momento com Deus</h2><label>O que Deus falou ao meu coração hoje?</label>{linhas}'
                 f'<label>Como vou colocar isso em prática?</label>{linhas}'
                 f'<div class="meta"><span class="ck"></span>Meta do dia: {e(c["meta"])}</div></div></section>')
    P.append('<section class="page" id="oracao-final"><div class="final"><div class="lab" style="color:var(--goldl)">Oração final</div>'
             + "".join(f"<p>{e(p)}</p>" for p in d["final"]) + "</div></section>")
    P.append('<section class="page" id="jornada"><div class="lab">Acompanhe</div><h2>Minha jornada de 13 dias</h2>'
             '<table><tr><th>Dia</th><th>Código</th><th>Meta</th><th></th></tr>'
             + "".join(f'<tr><td>{i}</td><td><b>{e(c["nome"])}</b></td><td>{e(c["meta"])}</td><td class="ck"></td></tr>'
                       for i, c in enumerate(codes, 1)) + "</table></section>")
    P.append('<section class="page" id="proximos"><div class="lab">Continue</div><h2>Próximos passos</h2><ul class="passos">'
             + "".join(f"<li>{e(p)}</li>" for p in PROXIMOS_PASSOS) + "</ul>"
             '<p class="aviso">Conteúdo devocional; não substitui acompanhamento médico, psicológico ou pastoral. '
             'Se estiver passando por um momento difícil, procure ajuda. O CVV atende gratuitamente pelo telefone 188, '
             '24 horas por dia, e pelo site cvv.org.br.</p></section>')
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(TITULO)} — ebook</title>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;0,700;1,400&family=Poppins:wght@500;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{chr(10).join(P)}
</body></html>"""


def main():
    d = ler_dados()
    (AQUI / "ebook-codigo-divino.md").write_text(gerar_markdown(d), encoding="utf-8")
    (AQUI / "ebook-codigo-divino.html").write_text(gerar_html(d), encoding="utf-8")
    print(f"OK: {len(d['codes'])} códigos → ebook-codigo-divino.md e ebook-codigo-divino.html")


if __name__ == "__main__":
    main()
