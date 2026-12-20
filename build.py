import json
from html import escape as e
from pathlib import Path
S=json.loads(Path("sources.json").read_text())
N=[[n.split('|') for n in row.split(';')] for row in Path("labels.txt").read_text().splitlines()]
assert [len(p) for p in S]==[len(p) for p in N]
sections={}
for line in (Path("guide.txt").read_text()+Path("more.txt").read_text()).splitlines():
 if line.startswith('@'):
  slug,*head=line[1:].split('|'); sections[slug]=[head,[]]
 elif line:
  row=line.split('|');assert len(row)==5,line;sections[slug][1].append(row)
ids=list(sections)[:5]
summaries=[
 ("Industrial recruitment and youth programs. The state GOP granted a primary-voting waiver.","Atracción de industria y programas juveniles. El partido le concedió una exención de su regla de votación.","1.0"),
 ("Detailed proposals on education, taxes and criminal justice. His written gas-tax plan calls for 60 days.","Propuestas detalladas sobre educación, impuestos y justicia penal. Su plan escrito para la gasolina se limita a 60 días.","2.0,2.1"),
 ("Rural care and senior property-tax relief. Court and regulatory records warrant separate review.","Atención rural y alivio predial para mayores. Por separado, conviene consultar su historial judicial y regulatorio.","3.0,3.4,3.5"),
 ("Local services and fiscal management. The county raised taxes in one budget year and held them flat the next.","Servicios locales y gestión fiscal. El condado subió impuestos un año y los mantuvo al siguiente.","4.0,4.1,4.2"),
 ("Income-tax elimination, infrastructure and explicit positions on abortion and girls’ sports.","Eliminación del impuesto sobre la renta, infraestructura y posturas explícitas sobre aborto y deporte femenino.","5.0")]
photo=['Alexis Cooper / WPDE','John Holt / SC Daily Gazette','Mark Lawhon / SC Daily Gazette','William Schofield / SC Daily Gazette','Hood Temple / SC Daily Gazette']
base='https://ichigoteguz.github.io/sc31-voter-guide/'
for l in [0,1]:
 def t(en,es):return (en,es)[l]
 def c(keys):
  if not keys:return ''
  links=[]
  for key in keys.split(','):
   a,b=map(int,key.split('.'));links.append(f'<a href="{e(S[a][b],quote=True)}">{e(N[a][b][l])}</a>')
  return f'<div class="citations" aria-label="{t("Sources","Fuentes")}">'+''.join(links)+'</div>'
 def entries(rows):
  return ''.join(f'<div class="entry{" question" if row[0]=="Question to ask" else ""}"><h3>{e(row[l])}</h3><p>{e(row[l+3])}</p>{c(row[2])}</div>' for row in rows)
 lang=t("en","es"); rel=t("","../"); alt=t("es/","../"); page=t("","es/")
 title=t("South Carolina Senate District 31","Distrito 31 del Senado de Carolina del Sur")
 desc=t("Compare all five Republican primary candidates, read their records, and check the original sources.","Compare a los cinco candidatos de la primaria republicana, consulte sus antecedentes y revise las fuentes originales.")
 navnames=[("compare",t("Compare","Comparar")),("profiles",t("Profiles","Perfiles")),("voting",t("Voting","Votación")),("tax",t("Tax law","Ley tributaria")),("money",t("Financing","Financiación")),("sources",t("Sources","Fuentes"))]
 nav=''.join(f'<a href="#{key}">{label}</a>' for key,label in navnames)
 quick='';profiles=''
 for j,k in enumerate(ids):
  h,rows=sections[k]; img=f'{rel}assets/{k}.webp'
  quick+=f'<article class="quick"><a href="#{k}" aria-label="{e(h[0])}"><img width="280" height="220" src="{img}" alt=""></a><a class="name" href="#{k}">{e(h[0])}</a><p>{e(summaries[j][l])}</p>{c(summaries[j][2])}</article>'
  profiles+=f'<article class="profile" id="{k}"><header class="profile-head"><figure><img width="140" height="140" alt="{t("Portrait of","Retrato de")} {e(h[0])}" loading="lazy" src="{img}"><figcaption>{e(photo[j])}</figcaption></figure><div><p class="eyebrow">{e(h[1+l])}</p><h2>{e(h[0])}</h2><a href="#{k}" aria-label="{t("Link to this profile","Enlace a este perfil")}"># {t("Profile link","Enlace al perfil")}</a></div></header><div class="body-grid">{entries(rows)}</div></article>'
 more=''.join(f'<section class="section detail" id="{k}"><h2>{e(sections[k][0][l])}</h2><div class="body-grid">{entries(sections[k][1])}</div></section>' for k in ['voting','tax','money'])
 groups=[t("Election and tax law","Elección y legislación tributaria"),*([sections[k][0][0] for k in ids]),t("Campaign finance","Financiación de campaña")]
 sources=''.join(f'<details class="source-group" open><summary>{group}</summary><ol>'+''.join(f'<li><a href="{e(url,quote=True)}">{e(N[i][j][l])}</a></li>' for j,url in enumerate(S[i]))+'</ol></details>' for i,group in enumerate(groups))
 out=f'''<!doctype html><html lang="{lang}" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)} · {t("Voter guide","Guía electoral")}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{base}{page}"><link rel="alternate" hreflang="en" href="{base}"><link rel="alternate" hreflang="es" href="{base}es/"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{base}assets/SC31-Portraits.png"><meta property="og:url" content="{base}{page}"><meta property="og:locale" content="{t("en_US","es_US")}"><link rel="stylesheet" href="{rel}site.css"><script defer src="{rel}site.js"></script></head><body>
<a class="skip" href="#main">{t("Skip to content","Saltar al contenido")}</a><header class="bar"><div><a class="brand" href="#main">SC / 31</a><div class="controls"><a id="language" class="button" href="{alt}" data-path="{alt}" lang="{t("es","en")}" hreflang="{t("es","en")}">{t("Español","English")}</a><button id="theme" type="button" aria-pressed="false">{t("Light mode","Modo claro")}</button><button id="share" type="button">{t("Copy link","Copiar enlace")}</button></div></div></header>
<main id="main"><section class="hero"><p class="eyebrow">{t("Republican special primary · January 26, 2027","Primaria especial republicana · 26 de enero de 2027")}</p><h1>{e(title)}</h1><p class="lead">{e(desc)}</p><p class="meta">{t("Research through December 19, 2026 · Independent guide, not an official election site.","Investigación hasta el 19 de diciembre de 2026 · Guía independiente, no es un sitio electoral oficial.")}</p><div class="actions"><a class="button primary" href="#compare">{t("Compare candidates","Comparar candidatos")}</a><a class="button" href="{rel}assets/SC31-Republican-Guide.pdf">{t("Original report (PDF)","Informe original en inglés (PDF)")}</a><button id="print" type="button">{t("Print / Save as PDF","Imprimir / Guardar como PDF")}</button></div><p id="share-status" role="status"></p><input id="share-url" aria-label="{t("Share link","Enlace para compartir")}" readonly hidden></section>
<nav class="jump" aria-label="{t("On this page","En esta página")}">{nav}</nav><section id="compare" class="section"><h2>{t("Five candidates at a glance","Los cinco candidatos de un vistazo")}</h2><p class="muted">{t("Select a candidate for the full record. Source links sit next to the claims they support.","Seleccione a un candidato para ver el perfil completo. Las fuentes están junto a las afirmaciones que respaldan.")}</p><div class="grid">{quick}</div><p class="note"><a href="{rel}assets/SC31-Portraits.png">{t("View original portrait sheet","Ver la lámina original de retratos")}</a></p></section>
<section id="profiles" class="section"><h2>{t("The records behind the campaigns","Los antecedentes detrás de las campañas")}</h2><p class="muted">{t("Campaign statements are promises, not outcomes. Court and financial records show specific events, not hidden motives.","Las declaraciones de campaña son promesas, no resultados. Los expedientes judiciales y financieros documentan hechos, no motivos ocultos.")}</p>{profiles}</section>{more}
<section class="section" id="sources"><h2>{t("Source directory","Directorio de fuentes")}</h2><p class="note">{t("Original records and reporting are generally in English. Early filings and public posts are snapshots, not complete histories. Portrait credits are listed with each profile.","Los documentos y reportajes originales generalmente están en inglés. Las primeras declaraciones y las publicaciones públicas no reflejan todo el historial. Cada perfil indica el crédito de su retrato.")}</p><div class="source-tools"><label for="filter">{t("Filter sources","Filtrar fuentes")}</label><input id="filter" type="search" autocomplete="off"></div><p id="no-sources" role="status" hidden>{t("No matching sources.","No hay fuentes que coincidan.")}</p>{sources}</section></main><footer><p class="note">{t("No candidate endorsement. Verify voting logistics with the state election commission.","Esta guía no respalda a ningún candidato. Verifique cómo votar con la comisión electoral estatal.")} </p>{c("0.0")}<a href="#main">{t("Back to top","Volver arriba")}</a></footer></body></html>'''
 dst=Path(page)/'index.html';dst.parent.mkdir(exist_ok=True);dst.write_text(out)
