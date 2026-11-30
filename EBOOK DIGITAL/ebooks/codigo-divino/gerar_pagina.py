#!/usr/bin/env python3
"""Gera ebook-codigo-divino-web.html: versão do ebook para ler na tela
(celular, computador, modo escuro). Usa os mesmos textos de gerar_ebook.py."""
from gerar_ebook import (AQUI, ANO, AUTOR, BOAS_VINDAS, PROXIMOS_PASSOS, SUBTITULO,
                         TITULO, e, ler_dados, pad)

CSS = """
/* VOICE everyday devotional, calm
   IDEA a pocket devotional book: cover band, then one chapter per code
   PICTURE the navy cover with the gold seal, and each code opening on its own navy plate
   COLOUR cream ground, navy ink and plates, gold accent (the app's own brand)
   TYPE Lora for display and text, Poppins for small labels
   LAYOUT cover band full width; contents as a grid; reading column of 680px; phone stacks */
:root{color-scheme:light dark;
--bg:light-dark(#FBF7EE,#0c1724);--paper:light-dark(#ffffff,#13243a);--ink:light-dark(#1F2B38,#ece5d6);
--muted:light-dark(#5d6672,#a9b2bd);--navy:#0F2A43;--navy2:#173F63;--gold:light-dark(#9a6f24,#E3BE7B);
--goldl:#E3BE7B;--cream2:light-dark(#F2EADA,#1b2f48);--line:light-dark(rgba(15,42,67,.16),rgba(227,190,123,.22))}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--ink);font:17px/1.65 'Lora',Georgia,serif;overflow-x:clip}
.gut{padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.lab{font-family:'Poppins',system-ui,sans-serif;font-size:13px;font-weight:600;color:var(--gold)}
h1,h2{line-height:1.1;letter-spacing:-.01em}
.capa{background:radial-gradient(ellipse at 75% 0,var(--navy2),var(--navy) 70%);color:#FBF7EE;
margin-top:calc(-1*env(safe-area-inset-top,0px));padding-top:calc(env(safe-area-inset-top,0px) + 3.5rem);padding-bottom:3.5rem}
.capa .in{max-width:1080px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:40px;align-items:center}
.capa h1{font-size:clamp(40px,7vw,64px);font-weight:700}
.capa .sub{font-style:italic;color:var(--goldl);font-size:clamp(18px,2.4vw,22px);margin:14px 0 22px;max-width:30ch}
.capa .meta{font-family:'Poppins',sans-serif;font-size:14px;color:rgba(251,247,238,.82)}
.capa .lab{color:var(--goldl)}
.selo{width:min(30vw,220px);height:auto}
.btn{display:inline-block;margin-top:24px;background:#C8963E;color:#1b1306;font:600 15px 'Poppins',sans-serif;padding:13px 24px;border-radius:99px;text-decoration:none}
.toc{max-width:1080px;margin:0 auto;padding-block:40px 10px}
.toc ol{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:10px;margin-top:12px}
.toc a{display:flex;gap:12px;align-items:baseline;background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--ink);text-decoration:none;font-size:16px}
.toc a:hover{border-color:var(--gold)}
.toc .n{font:600 13px 'Poppins',sans-serif;color:var(--gold);min-width:20px}
main{max-width:680px;margin:0 auto;padding-block:20px 60px}
section{padding-top:48px}
section h2{font-size:clamp(28px,4.4vw,36px);color:var(--ink);margin:6px 0 16px}
p{margin-bottom:14px}
.passo{display:grid;grid-template-columns:34px minmax(0,1fr);gap:12px;margin:14px 0}
.passo i{font:600 14px 'Poppins',sans-serif;font-style:normal;width:34px;height:34px;border-radius:50%;background:var(--navy);color:var(--goldl);display:flex;align-items:center;justify-content:center}
.passo span{display:block;color:var(--muted);font-size:16px}
.placa{background:radial-gradient(ellipse at 75% 0,var(--navy2),var(--navy));color:#FBF7EE;border-radius:18px;padding:26px 24px;border:1px solid rgba(200,150,62,.5)}
.placa .num{font:600 44px/1 'Poppins',sans-serif;color:#C8963E}
.placa h2{color:#FBF7EE;margin:8px 0 0}
.verso{border-left:4px solid #C8963E;background:var(--cream2);padding:16px 18px;border-radius:0 14px 14px 0;font-style:italic;font-size:19px;margin:18px 0 8px}
.verso b{display:block;font:600 13px 'Poppins',sans-serif;font-style:normal;color:var(--gold);margin-top:8px}
h3{font:600 13px 'Poppins',sans-serif;color:var(--gold);margin:24px 0 8px}
.box{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin-top:18px}
.box h3,.afirm h3{margin-top:0}
.afirm{background:var(--navy);color:#FBF7EE;font-style:italic;border-radius:14px;padding:16px 18px;margin-top:14px}
.afirm h3{color:var(--goldl)}
.oracao{font-style:italic;color:var(--muted);margin-top:8px}
.diario{margin-top:22px;background:var(--cream2);border:1px solid var(--line);border-radius:16px;padding:16px 18px}
.diario b{display:block;font-size:19px;margin-bottom:6px}
.diario li{margin:4px 0 4px 20px;color:var(--muted);font-size:16px}
.diario .meta{margin-top:10px;font:500 14px 'Poppins',sans-serif;color:var(--ink)}
.final{text-align:center;background:radial-gradient(ellipse at 75% 0,var(--navy2),var(--navy));color:#FBF7EE;border-radius:18px;padding:34px 24px}
.final p{font-style:italic;font-size:19px}
.final .lab{color:var(--goldl)}
.scroll{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:16px}
th{font:600 13px 'Poppins',sans-serif;color:var(--gold);text-align:left;border-bottom:2px solid var(--ink);padding:8px 6px}
td{border-bottom:1px solid var(--line);padding:9px 6px;vertical-align:top}
td:first-child{white-space:nowrap;color:var(--gold);font-family:'Poppins',sans-serif}
ul.lista li{margin:0 0 10px 20px}
.aviso{font-size:14px;color:var(--muted);border-top:1px solid var(--line);margin-top:24px;padding-top:14px}
.topo{display:inline-block;margin-top:16px;font:500 14px 'Poppins',sans-serif;color:var(--gold);text-decoration:none}
footer{text-align:center;font:13px 'Poppins',sans-serif;color:var(--muted);padding-block:24px 40px}
@media(max-width:640px){.capa .in{grid-template-columns:minmax(0,1fr)}.selo{width:110px;order:-1}body{font-size:16.5px}}
"""

SELO = """<svg class="selo" viewBox="0 0 100 100" fill="none" stroke="#C8963E" stroke-width="2" aria-hidden="true">
<circle cx="50" cy="50" r="47" opacity=".45"/><circle cx="50" cy="50" r="39"/><circle cx="50" cy="50" r="33" opacity=".35"/>
<path d="M50 20v60M30 42h40" stroke-width="3"/><path d="M50 8v6M50 86v6M8 50h6M86 50h6" opacity=".6"/></svg>"""


def main():
    d = ler_dados()
    codes = d["codes"]
    toc = [("boas-vindas", "", "Boas-vindas"), ("como-usar", "", "Como usar")]
    toc += [(f"codigo-{i}", pad(i), c["nome"]) for i, c in enumerate(codes, 1)]
    toc += [("oracao-final", "", "Oração final"), ("jornada", "", "Minha jornada"), ("proximos", "", "Próximos passos")]
    S = []
    S.append('<section id="boas-vindas"><div class="lab">Antes de começar</div><h2>Boas-vindas</h2>'
             + "".join(f"<p>{e(p)}</p>" for p in BOAS_VINDAS) + "</section>")
    S.append('<section id="como-usar"><div class="lab">Passo a passo</div><h2>Como usar este devocional</h2>'
             + "".join(f'<div class="passo"><i>{e(s["n"])}</i><div><b>{e(s["t"])}</b><span>{e(s["d"])}</span></div></div>'
                       for s in d["como"]) + "</section>")
    for i, c in enumerate(codes, 1):
        prox = f"codigo-{i+1}" if i < len(codes) else "oracao-final"
        S.append(f'<section id="codigo-{i}"><div class="placa"><div class="lab" style="color:var(--goldl)">Código</div>'
                 f'<div class="num">{pad(i)}</div><h2>{e(c["titulo"])}</h2></div>'
                 f'<div class="verso">“{e(c["verso"])}”<b>{e(c["ref"])}</b></div>'
                 '<h3>Para refletir</h3>' + "".join(f"<p>{e(p)}</p>" for p in c["refletir"])
                 + f'<div class="box"><h3>Na prática</h3>{e(c["pratica"])}</div>'
                 f'<div class="afirm"><h3>Afirmação</h3>“{e(c["afirmacao"])}”</div>'
                 f'<h3>Oração</h3><p class="oracao">{e(c["oracao"])}</p>'
                 '<div class="diario"><b>Meu momento com Deus</b><ul>'
                 '<li>O que Deus falou ao meu coração hoje?</li><li>Como vou colocar isso em prática?</li></ul>'
                 f'<div class="meta">Meta do dia: {e(c["meta"])}</div></div>'
                 f'<a class="topo" href="#{prox}">Próximo ›</a> &nbsp; <a class="topo" href="#sumario">Sumário</a></section>')
    S.append('<section id="oracao-final"><div class="final"><div class="lab">Oração final</div>'
             + "".join(f"<p>{e(p)}</p>" for p in d["final"]) + "</div></section>")
    S.append('<section id="jornada"><div class="lab">Acompanhe</div><h2>Minha jornada de 13 dias</h2><div class="scroll"><table>'
             '<tr><th>Dia</th><th>Código</th><th>Meta</th></tr>'
             + "".join(f'<tr><td>{pad(i)}</td><td><b>{e(c["nome"])}</b></td><td>{e(c["meta"])}</td></tr>'
                       for i, c in enumerate(codes, 1)) + "</table></div></section>")
    S.append('<section id="proximos"><div class="lab">Continue</div><h2>Próximos passos</h2><ul class="lista">'
             + "".join(f"<li>{e(p)}</li>" for p in PROXIMOS_PASSOS) + "</ul>"
             '<p class="aviso">Citações bíblicas: João Ferreira de Almeida (domínio público). Conteúdo devocional; '
             'não substitui acompanhamento médico, psicológico ou pastoral. Se estiver passando por um momento difícil, '
             'procure ajuda. O CVV atende gratuitamente pelo telefone 188, 24 horas por dia.</p></section>')

    pagina = f"""<title>Ebook Código Divino</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;0,700;1,400&family=Poppins:wght@500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
<header class="capa gut"><div class="in"><div>
<div class="lab">Devocional de 13 dias</div><h1>{e(TITULO)}</h1><div class="sub">{e(SUBTITULO)}</div>
<div class="meta">10 minutos por dia · Leia, pratique, ore e anote</div>
<a class="btn" href="#codigo-1">Começar pelo Código 01</a></div>{SELO}</div></header>
<nav class="toc gut" id="sumario"><div class="lab">Sumário</div><ol>
{"".join(f'<li><a href="#{a}"><span class="n">{n}</span>{e(t)}</a></li>' for a, n, t in toc)}
</ol></nav>
<main class="gut">{"".join(S)}</main>
<footer class="gut">© {ANO} {e(AUTOR)}. Todos os direitos reservados. Uso pessoal; proibido compartilhar ou revender.</footer>
"""
    (AQUI / "ebook-codigo-divino-web.html").write_text(pagina, encoding="utf-8")
    print("OK: ebook-codigo-divino-web.html")


if __name__ == "__main__":
    main()
