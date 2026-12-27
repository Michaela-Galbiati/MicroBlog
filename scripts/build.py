"""Generate only this new educational edition; legacy assets are never copied."""
from html import escape as e
from pathlib import Path
from math import ceil
import shutil
import re
from itertools import count
DIAGRAM_IDS=count(1)
from articles import ARTICLES,CATEGORIES,SOURCES
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dist"
TEMPLATE=(ROOT/"index.html").read_text()
IMAGES={
 "diatomaceas":("Diatomáceas do gelo marinho antártico","Gordon T. Taylor / NOAA Corps Collection (1983)","Domínio público","https://commons.wikimedia.org/wiki/File:Diatoms_through_the_microscope.jpg",""),
 "leveduras":("Células de Saccharomyces cerevisiae, microscopia DIC","Masur / Wikimedia Commons (2010)","Domínio público","https://commons.wikimedia.org/wiki/File:S_cerevisiae_under_DIC_microscopy.jpg",""),
 "fagos":("Bacteriófagos T4 em microscopia eletrônica","AFADadcADSasd / Wikimedia Commons (2017)","CC BY 4.0","https://commons.wikimedia.org/wiki/File:Bacteriophage.jpg","https://creativecommons.org/licenses/by/4.0/"),
 "bacilo":("Corte de uma célula de Bacillus subtilis, microscopia eletrônica","Peter Highton (1968) / Wikimedia Commons","CC0 1.0","https://commons.wikimedia.org/wiki/File:Bacillus_subtilis_image.jpg","https://creativecommons.org/publicdomain/zero/1.0/"),
 "paramecio":("Paramecium bursaria observado ao microscópio","Cucumberkvp / Wikimedia Commons","Domínio público","https://commons.wikimedia.org/wiki/File:Paramecium_Bursaria.jpg",""),
}
ARTICLE_IMAGES={"fitoplancton":"diatomaceas","leveduras":"leveduras","bacteriofagos":"fagos","bacterias":"bacilo","protozoarios":"paramecio"}
ART_BY_ID={a[0]:a for a in ARTICLES}
PALETTE={"bacteria":("#203b41","#a4ded0"),"fungus":("#453046","#f1b8c6"),"virus":("#2c354c","#bdc6ff"),"archaea":("#60452f","#ffcc8e"),"algae":("#163a54","#83d5f8"),"microbiome":("#263b4c","#b2d6d4"),"environment":("#4d492d","#dfdf9a"),"health":("#663c39","#ffd3ac")}

def mins(a): return max(2,ceil(sum(len(p.split()) for _,p in a[5])/175))
def url(a): return f"/artigos/{a[0]}/"
def credits(key):
 title,author,license,source,license_url=IMAGES[key]
 l=f'<a href="{license_url}" target="_blank" rel="noopener noreferrer">{e(license)}</a>' if license_url else e(license)
 return f'{e(title)} · <a href="{source}" target="_blank" rel="noopener noreferrer">{e(author)}</a> · {l}. Redimensionada e convertida para WebP; miniaturas recortadas visualmente.'
def real_image(key,zoom=False,priority=False):
 title,author,license,source,_=IMAGES[key]
 img=f'<img src="/images/{key}.webp" alt="{e(title)}" loading="{"eager" if priority else "lazy"}" decoding="async">'
 if zoom: return f'<figure class="photo"><button class="photo-zoom" type="button" data-image="{key}" aria-label="Ampliar: {e(title)}">{img}<span class="zoom-label" aria-hidden="true">＋ Ampliar imagem</span></button><figcaption>{credits(key)}</figcaption></figure>'
 return f'<div class="photo-card">{img}<span class="image-badge">MICROGRAFIA REAL</span></div>'
def illustration(category):
 kind=CATEGORIES[category][2]; bg,fg=PALETTE[kind]; pattern=f"dot-{kind}-{next(DIAGRAM_IDS)}"
 # Original educational geometric drawings, never presented as photomicrographs.
 if kind in ("bacteria","archaea"):
  content=''.join(f'<g transform="translate({x} {y}) rotate({a})"><rect x="-51" y="-20" width="102" height="40" rx="20" fill="{fg}" opacity=".65" stroke="{fg}" stroke-width="3"/><path d="M-24 -3q12 -13 24 2t25 -1" stroke="{bg}" fill="none" stroke-width="3"/></g>' for x,y,a in [(90,88,30),(230,66,-24),(318,163,47),(140,210,-37),(410,75,16)])
 elif kind=="fungus":
  content=''.join(f'<g transform="translate({x} {y})"><ellipse rx="36" ry="45" fill="{fg}" opacity=".5" stroke="{fg}" stroke-width="3"/><circle cx="28" cy="-35" r="19" fill="{fg}" opacity=".8"/><circle cx="-8" cy="6" r="12" fill="none" stroke="{bg}" stroke-width="3"/></g>' for x,y in [(110,90),(270,120),(390,65),(176,216),(396,222)])
 elif kind=="virus":
  content=''.join(f'<g transform="translate({x} {y})"><polygon points="0,-32 29,-16 29,16 0,32 -29,16 -29,-16" fill="{fg}" opacity=".7"/><path d="M0 32V67M0 67L-24 83M0 67L24 83M0 67V88" stroke="{fg}" stroke-width="4" stroke-linecap="round"/></g>' for x,y in [(108,75),(250,150),(396,58)])
 elif kind=="algae":
  content=''.join(f'<g transform="translate({x} {y}) rotate({a})"><ellipse rx="19" ry="65" stroke="{fg}" stroke-width="4" fill="{fg}" opacity=".28"/><path d="M0 -60V60" stroke="{fg}" stroke-width="2"/><path d="M-16 -34H16M-18 -16H18M-18 0H18M-18 16H18M-16 34H16" stroke="{fg}" stroke-width="2"/></g>' for x,y,a in [(95,90,45),(250,65,-45),(397,135,36),(156,214,-26),(300,216,82)])
 else:
  content=''.join(f'<g transform="translate({x} {y})"><circle r="{r}" fill="{fg}" opacity=".16"/><circle r="{r-7}" fill="none" stroke="{fg}" stroke-width="2"/><circle r="{max(5,r//3)}" fill="{fg}" opacity=".8"/></g>' for x,y,r in [(100,80,36),(250,135,63),(390,65,40),(130,218,48),(408,218,52),(315,35,15)])
 return f'<div class="diagram" style="--pic-bg:{bg};--pic-line:{fg}"><svg viewBox="0 0 500 280" aria-hidden="true"><defs><pattern id="{pattern}" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1" fill="{fg}" opacity=".25"/></pattern></defs><rect width="500" height="280" fill="{bg}"/><rect width="500" height="280" fill="url(#{pattern})"/>{content}</svg><span class="image-badge">ILUSTRAÇÃO ESQUEMÁTICA</span></div>'

def art(a): return real_image(ARTICLE_IMAGES[a[0]]) if a[0] in ARTICLE_IMAGES else illustration(a[2])
def card(a):
 slug,title,category,deck,concept,sections,point,refs=a
 searchable=f"{title} {CATEGORIES[category][0]} {deck} {concept} "+' '.join(h+' '+p for h,p in sections)
 return f'<article class="card reveal" data-article data-category="{category}" data-search="{e(searchable)}"><a class="card-visual" href="{url(a)}" aria-hidden="true" tabindex="-1">{art(a)}</a><div class="card-copy"><p class="overline">{e(CATEGORIES[category][0])} <span>· {mins(a)} min de leitura</span></p><h2><a href="{url(a)}">{e(title)}</a></h2><p>{e(deck)}</p><a class="read" href="{url(a)}" aria-label="Ler artigo: {e(title)}">Ler artigo <span>↗</span></a></div></article>'
def section_heading(kicker,title,desc=''):return f'<div class="section-heading reveal"><p class="overline">{e(kicker)}</p><h1>{e(title)}</h1><p>{e(desc)}</p></div>'
def cat_tiles(): return ''.join(f'<a class="cat-tile reveal" href="/temas/{k}/"><span class="cat-num">{i:02}</span><div><h3>{e(v[0])}</h3><p>{e(v[1])}</p></div><span class="cat-arrow">↗</span></a>' for i,(k,v) in enumerate(CATEGORIES.items(),1))
def home():
 pick=ART_BY_ID["fitoplancton"]
 return f'''<section class="hero wrap"><div class="hero-copy"><p class="overline">REVISTA DIGITAL DE MICROBIOLOGIA <span class="live-dot"></span></p><h1>Um universo<br> <em>invisível.</em></h1><p>Conheça as formas de vida microscópicas e as entidades que transformam o planeta, nossos alimentos e o próprio corpo. Ciência acessível, referências reais e curiosidade sem fronteiras.</p><div class="actions"><a class="button" href="/artigos/">Explorar artigos <span>↗</span></a><a class="text-link" href="/galeria/">Ver micrografias →</a></div><div class="hero-meta"><span>{len(ARTICLES)} artigos</span><span>8 temas</span><span>5 micrografias reais</span></div></div><div class="hero-feature"><a href="{url(pick)}" class="hero-photo">{real_image("diatomaceas",priority=True)}<span class="hero-photo-label">FOCO 01 · FITOPLÂNCTON</span></a><div class="feature-caption"><p>EM DESTAQUE · BIOLOGIA MARINHA</p><a href="{url(pick)}">{e(pick[1])} <span>↗</span></a><small>Imagem: Gordon T. Taylor / NOAA · <a href="/galeria/">Créditos</a></small></div></div></section>
 <div class="topic-band"><div class="wrap"><b>EXPLORE O MICRO MUNDO</b>{''.join(f'<a href="/temas/{k}/">{e(v[0])}</a>' for k,v in CATEGORIES.items())}</div></div>
 <section class="wrap section"><div class="section-title reveal"><div><p class="overline">EDIÇÃO 01 / LEITURAS ESSENCIAIS</p><h2>Ciência em foco</h2></div><a class="text-link" href="/artigos/">Todos os artigos →</a></div><div class="cards">{''.join(card(ART_BY_ID[k]) for k in ["microbioma-humano","bacterias","leveduras","arqueias","bacteriofagos","protozoarios"])}</div></section>
 <section class="atlas-band"><div class="wrap section"><div class="section-title reveal"><div><p class="overline">GUIA DE MICROBIOLOGIA</p><h2>Explore por tema</h2></div><a class="text-link" href="/atlas/">Consultar atlas →</a></div><div class="cat-grid">{cat_tiles()}</div></div></section>
 <section class="wrap section"><div class="section-title reveal"><div><p class="overline">DO LABORATÓRIO AO PLANETA</p><h2>Outros horizontes</h2></div><a href="/artigos/" class="text-link">Buscar no acervo →</a></div><div class="cards">{''.join(card(ART_BY_ID[k]) for k in ["rizobios","metagenomica","antibioticos"])}</div></section>
 <section class="wrap section mission reveal"><p class="overline">SOBRE O PROJETO</p><h2>Ciência para quem<br> gosta de fazer perguntas.</h2><p>Textos originais de divulgação científica, fontes institucionais e artigos de pesquisa. O MicroBlog convida você a conhecer a biodiversidade microscópica sem confundir descobertas com recomendações clínicas.</p><a class="button" href="/sobre/">Conheça o MicroBlog ↗</a></section>'''
def catalog():
 opts=''.join(f'<option value="{k}">{e(v[0])}</option>' for k,v in CATEGORIES.items())
 return f'''<section class="wrap section">{section_heading("ACERVO DIGITAL","Artigos e descobertas","Explore todos os textos de microbiologia publicados nesta edição.")}<div class="controls" hidden><label>Buscar no acervo<input id="query" type="search" placeholder="Ex.: arqueias, fitoplâncton, DNA" maxlength="100"></label><label>Filtrar por tema<select id="category"><option value="all">Todos os temas</option>{opts}</select></label><button class="secondary" type="button" id="clear">Limpar filtros</button></div><p class="result" id="result" role="status">{len(ARTICLES)} artigos</p><div class="cards">{''.join(card(a) for a in ARTICLES)}</div><div id="empty" class="empty" hidden><h2>Nenhum artigo encontrado</h2><p>Tente outros termos ou escolha outro tema.</p></div></section>'''
def category_page(key):
 title,desc,_=CATEGORIES[key]; items=[a for a in ARTICLES if a[2]==key]
 return f'<section class="wrap section"><a href="/atlas/" class="text-link">← Todos os temas</a>{section_heading("CADERNO TEMÁTICO",title,desc)}<div class="category-visual">{illustration(key)}<div><p class="overline">{len(items):02} ARTIGOS</p><h2>Uma nova escala de descoberta.</h2><p>{e(desc)}</p></div></div><div class="cards">{ "".join(card(a) for a in items) }</div></section>'
def article(a):
 slug,title,category,deck,concept,sections,point,refs=a
 visual=real_image(ARTICLE_IMAGES[slug],True,True) if slug in ARTICLE_IMAGES else f'<figure class="article-diagram">{illustration(category)}<figcaption>Ilustração editorial; sem escala, não é micrografia.</figcaption></figure>'
 links=''.join(f'<li><a href="{SOURCES[k][1]}" target="_blank" rel="noopener noreferrer">{e(SOURCES[k][0])} ↗</a></li>' for k in refs)
 related=([x for x in ARTICLES if x[2]==category and x[0]!=slug]+[x for x in ARTICLES if x[2]!=category])[:3]
 paras=''.join(f'<section class="article-section" id="parte-{i}"><h2>{e(h)}</h2><p>{e(p)}</p></section>' for i,(h,p) in enumerate(sections,1))
 toc=''.join(f'<a href="#parte-{i}">{i:02} · {e(h)}</a>' for i,(h,_) in enumerate(sections,1))
 return f'''<article class="wrap section article"><nav class="breadcrumbs" aria-label="Trilha de navegação"><a href="/">Início</a> / <a href="/artigos/">Artigos</a> / <a href="/temas/{category}/">{e(CATEGORIES[category][0])}</a></nav><div class="article-title"><p class="overline">{e(CATEGORIES[category][0])} · EDIÇÃO DE DEZEMBRO 2026 · {mins(a)} MIN</p><h1>{e(title)}</h1><p class="deck">{e(deck)}</p><div class="byline">Redação MicroBlog <span>·</span> Divulgação científica</div></div>{visual}<div class="article-layout"><aside class="toc"><p class="overline">NESTE ARTIGO</p>{toc}<a href="#referencias">Referências científicas ↗</a></aside><div class="article-main">{paras}<aside class="takeaway"><span>PARA LEMBRAR</span><p>{e(point)}</p></aside><section class="references" id="referencias"><h2>Para aprofundar</h2><p>Fontes consultadas na preparação deste texto:</p><ul>{links}</ul><p class="small">Conteúdo educativo, não revisado por pares nem destinado a diagnóstico, tratamento ou aconselhamento individual.</p></section></div></div></article><section class="wrap section related"><div class="section-title"><h2>Continue lendo</h2><a class="text-link" href="/artigos/">Ver acervo →</a></div><div class="cards">{''.join(card(x) for x in related)}</div></section>'''
def modal():
 # Source/credit HTML is copied from visible photo caption, never fetched via JavaScript.
 return '''<dialog id="image-dialog" class="image-dialog" aria-labelledby="image-title"><div class="dialog-head"><h2 id="image-title">Micrografia</h2><button type="button" class="close-modal" aria-label="Fechar imagem">×</button></div><img id="large-image" alt=""><p class="dialog-caption" id="image-credit"></p></dialog>'''
def gallery():
 return f'<section class="wrap section">{section_heading("ATLAS VISUAL","Sob o microscópio","Cinco micrografias autênticas, com autoria, origem e licença identificadas. Selecione uma imagem para ampliar.")}<div class="gallery">{ "".join(real_image(k,True) for k in IMAGES) }</div><p class="small">As ilustrações esquemáticas utilizadas em outros artigos são identificadas separadamente. As imagens reais não são geradas por IA.</p></section>'
def atlas():
 return f'''<section class="wrap section">{section_heading("GUIA VISUAL","Atlas do mundo micro","Um índice para conhecer grupos de microrganismos e os ambientes que habitam. Vírus são entidades acelulares estudadas pela microbiologia.")}<div class="cat-grid">{cat_tiles()}</div><div class="glossary"><h2>Glossário essencial</h2>{''.join(f'<details><summary>{e(k)}</summary><p>{e(v)}</p></details>' for k,v in [("Microrganismo","Organismo de escala microscópica, como muitas bactérias, arqueias, fungos e protistas."),("Eucarioto","Organismo cujas células tipicamente possuem núcleo membranoso."),("Microbiota","Conjunto de microrganismos de um ambiente definido."),("Microbioma","Comunidade microbiana e, em usos mais abrangentes, o conjunto de seus genes e interações."),("Fermentação","Processo metabólico de transformação de moléculas orgânicas para obtenção de energia."),("Metagenômica","Estudo genético de material proveniente de uma comunidade de organismos."),("Diatomácea","Microalga eucariótica com revestimento mineral característico de sílica.")])}</div></section>'''
def about():
 return f'''<section class="wrap section">{section_heading("QUEM SOMOS","MicroBlog: curiosidade em escala microscópica","Projeto de divulgação científica e portfólio de Michaela Galbiati.")}<div class="about-grid"><article><h2>Propósito</h2><p>Apresentar microbiologia em linguagem acessível, aproximando conceitos acadêmicos da vida cotidiana, do ambiente e da tecnologia.</p></article><article><h2>Política editorial</h2><p>Os textos são sínteses de divulgação baseadas nas fontes citadas, redigidas com auxílio de IA e sem revisão por pares. Cada artigo distingue conhecimento científico de interpretação. Nenhum texto oferece protocolos laboratoriais ou recomendações clínicas.</p></article><article><h2>Direitos e privacidade</h2><p>Micrografias reais têm autoria, fonte e licença indicadas. Ilustrações esquemáticas são autorais. A busca é local, não há login, rastreadores, coleta de dados pessoais nem envio de comentários.</p><a href="/galeria/" class="text-link">Galeria e créditos →</a></article></div><h2>Fontes do projeto</h2><ul class="sources">{''.join(f'<li><a href="{v[1]}" target="_blank" rel="noopener noreferrer">{e(v[0])} ↗</a></li>' for v in SOURCES.values())}</ul></section>'''
def write(path,title,main,active,description="",canonical=None):
 html=TEMPLATE.replace("{{TITLE}}",e(title)).replace("{{DESCRIPTION}}",e(description or "MicroBlog: artigos de microbiologia com ciência acessível, ilustrações e micrografias reais.")).replace("{{MAIN}}",main+modal()).replace("{{CANONICAL}}",canonical or ("/"+path+"/" if path else "/"))
 html=html.replace(f'href="{active}" data-nav',f'href="{active}" aria-current="page" data-nav')
 dest=OUT/path/"index.html";dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html)
if OUT.exists():shutil.rmtree(OUT)
OUT.mkdir()
for f in ("portfolio.css","app.js","LICENSE","favicon.png"):
 if (ROOT/f).exists():shutil.copy2(ROOT/f,OUT/f)
(OUT/"images").mkdir()
for key in IMAGES:shutil.copy2(ROOT/"images"/(key+".webp"),OUT/"images"/(key+".webp"))
write("","Microbiologia e ciência",home(),"/")
write("artigos","Artigos e descobertas",catalog(),"/artigos/")
write("atlas","Atlas de microbiologia",atlas(),"/atlas/")
write("galeria","Galeria de micrografias",gallery(),"/galeria/")
write("sobre","Sobre o MicroBlog",about(),"/sobre/")
for key,(title,desc,_) in CATEGORIES.items():write(f"temas/{key}",title,category_page(key),"/atlas/",desc)
for a in ARTICLES:write(f"artigos/{a[0]}",a[1],article(a),"/artigos/",a[3])
# Existing inbound links remain valid without retaining obsolete terminology or functionality.
write("pautas","Artigos e descobertas",catalog(),"/artigos/",canonical="/artigos/")
for old,new in {"probioticos":"probioticos","antibioticos":"antibioticos","vacinas":"vacinas","higiene-das-maos":"higiene-das-maos"}.items():
 a=ART_BY_ID[new];write(f"pautas/{old}",a[1],article(a),"/artigos/",a[3],url(a))
for old in ["marcadas","pautas/burnout"]:
 write(old,"Acervo de microbiologia",catalog(),"/artigos/",canonical="/artigos/")
print(f"{len(list(OUT.rglob('index.html')))} páginas · {len(ARTICLES)} artigos · {len(IMAGES)} micrografias")
