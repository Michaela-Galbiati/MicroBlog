"""Generate nine standalone editorial pages and only the approved local assets."""
from html import escape
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
TEMPLATE = (ROOT / "index.html").read_text(encoding="utf-8")
CATEGORIES = {"mente": "Corpo e mente", "prevencao": "Saúde e prevenção", "cuidados": "Cuidados"}
TOPICS = [
    ("probioticos", "Probióticos", "mente", "microbiota",
     "Exemplo de pauta sobre microbiota e a linguagem utilizada em divulgação científica.",
     "Como uma publicação poderia diferenciar os termos utilizados em pesquisas de microbiota de afirmações comerciais?",
     ["Apresentar os termos e o contexto em que aparecem na literatura.", "Organizar a diferença entre hipótese, resultado e interpretação.", "Reservar espaço para referências e revisão técnica antes de qualquer publicação."],
     "Verificar se a fonte identifica o contexto, a data e as limitações do estudo, sem confundir uma hipótese com uma recomendação.",
     "Este modelo não inclui indicação de produtos, suplementos ou eficácia clínica."),
    ("vacinas", "Vacinas", "prevencao", "vacinas",
     "Exemplo de pauta sobre fontes e contexto de informação em saúde pública.",
     "Como organizar uma pauta de saúde pública de forma que a origem e a data da informação sejam claras?",
     ["Definir a pergunta editorial e o público pretendido.", "Identificar as fontes institucionais e o período a que a informação se refere.", "Prever revisão especializada e atualização antes da publicação."],
     "Distinguir uma notícia, uma opinião e uma publicação institucional; conferir a data e o contexto de cada referência.",
     "Não há calendário, indicação de vacina ou instruções neste exemplo."),
    ("higiene-das-maos", "Higiene das mãos", "cuidados", "higiene",
     "Exemplo de pauta para organizar conteúdo educativo sobre hábitos de higiene.",
     "Como apresentar uma pauta educativa com subtítulos claros e referências visíveis?",
     ["Planejar um título e uma breve introdução.", "Organizar os subtítulos de forma que a leitura seja fácil de percorrer.", "Reservar campos para orientações institucionais revisadas e materiais acessíveis."],
     "Verificar se a fonte é responsável pela informação, se está atualizada e se a linguagem corresponde ao público.",
     "Este é um modelo de apresentação, não um guia de procedimento."),
    ("burnout", "Burnout", "mente", "burnout",
     "Exemplo de pauta sobre a comunicação de temas de saúde no trabalho.",
     "Como contextualizar temas de saúde no trabalho sem transformar um texto em avaliação individual?",
     ["Delimitar o tema e a finalidade editorial.", "Separar conceitos, contexto e questões que exigem revisão especializada.", "Prever uma revisão de linguagem que evite rótulos e generalizações."],
     "Identificar a autoria, o escopo e as limitações da referência antes de extrair conclusões.",
     "Este modelo não inclui avaliação de sintomas, diagnóstico ou tratamento."),
    ("antibioticos", "Antibióticos", "prevencao", "antibioticos",
     "Exemplo de pauta sobre a apresentação de conceitos e referências de medicamentos.",
     "Como estruturar uma pauta sobre medicamentos sem oferecer instruções de uso?",
     ["Separar os conceitos gerais das perguntas em aberto.", "Prever referências oficiais identificadas por data e escopo.", "Reservar uma etapa de revisão profissional antes de qualquer informação clínica."],
     "Conferir a origem da informação e não atribuir recomendações a uma fonte sem uma referência verificável.",
     "Não há orientações de uso, dosagem ou indicação de medicamentos."),
]

NOTICE = '''<aside class="notice" aria-label="Escopo do protótipo"><strong>Uma demonstração de interface.</strong><p>As pautas são exemplos de organização editorial, não artigos médicos revisados, diagnósticos, tratamentos ou recomendações de saúde.</p></aside>'''

def heading(eyebrow, title, intro):
    return f'<div class="page-heading"><p class="eyebrow">{escape(eyebrow)}</p><h1>{escape(title)}</h1><p class="muted">{escape(intro)}</p></div>'

def save_button(slug, title):
    return f'<button type="button" class="save" data-save="{slug}" data-title="{escape(title)}" aria-pressed="false" hidden>Marcar pauta</button>'

def card(topic):
    slug, title, category, icon, description, *_ = topic
    return f'''<article class="card" data-id="{slug}" data-category="{category}" data-title="{escape(title)}">
      <div class="icon {icon}" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
      <div class="card-copy"><p class="tag">{escape(CATEGORIES[category].upper())}</p><h2>{escape(title)}</h2><p>{escape(description)}</p>
      <a class="detail-link" href="/pautas/{slug}/">Ler pauta: {escape(title)}</a>{save_button(slug, title)}</div></article>'''

def catalog():
    options = ''.join(f'<option value="{key}">{escape(text)}</option>' for key, text in CATEGORIES.items())
    return f'''<section class="section" data-view="catalog">{heading("01 / CATÁLOGO", "Pautas editoriais", "Explore cinco temas. Busque, filtre por seção e abra os detalhes de cada pauta.")}
    <div class="controls" hidden><label class="search" for="query">Buscar por tema<input id="query" type="search" placeholder="Ex.: vacinas"></label>
    <label for="category">Seção<select id="category"><option value="all">Todas as seções</option>{options}</select></label>
    <button class="secondary" type="button" id="clear">Limpar filtros</button></div>
    <p id="result" role="status" aria-live="polite">5 pautas disponíveis.</p><div class="cards">{''.join(card(t) for t in TOPICS)}</div></section>{NOTICE}'''

def marked():
    return f'''<section class="section" data-view="marked">{heading("02 / LEITURA", "Pautas marcadas", "Seus itens de leitura são mantidos apenas nesta sessão da aba, sem cadastro ou envio de dados.")}
    <div class="page-actions"><a class="secondary" href="/pautas/">Explorar todas as pautas</a><button class="secondary" id="clear-marks" type="button" hidden>Limpar marcações</button></div>
    <p id="result" role="status" aria-live="polite">Ative o JavaScript para exibir suas marcações.</p>
    <div class="cards">{''.join(card(t).replace('<article class="card"', '<article hidden class="card"') for t in TOPICS)}</div>
    <div class="empty" id="empty" hidden><h2>Nenhuma pauta marcada</h2><p>Adicione uma pauta ao abrir o catálogo ou os detalhes.</p><a class="button" href="/pautas/">Explorar pautas</a></div></section>{NOTICE}'''

def detail(topic):
    slug, title, category, icon, description, question, stages, evaluation, limitation = topic
    related = [t for t in TOPICS if t[0] != slug and t[2] == category]
    if not related:
        related = [t for t in TOPICS if t[0] != slug][:2]
    return f'''<article class="section detail">
    <a class="detail-link" href="/pautas/">Voltar às pautas</a>
    <div class="detail-hero"><div>{heading(CATEGORIES[category].upper() + " / MODELO EDITORIAL", title, description)}{save_button(slug,title)}</div>
      <div class="icon {icon} detail-art" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
    </div>
    <div class="article-body"><section><p class="eyebrow">01 / QUESTÃO ORIENTADORA</p><h2>O ponto de partida</h2><p>{escape(question)}</p></section>
    <section><p class="eyebrow">02 / ESTRUTURA</p><h2>Como organizar a pauta</h2><ol class="editorial-steps">{''.join(f'<li>{escape(s)}</li>' for s in stages)}</ol></section>
    <section><p class="eyebrow">03 / LEITURA CRÍTICA</p><h2>Como avaliar uma referência</h2><p>{escape(evaluation)}</p></section>
    <aside class="callout"><strong>Limites desta pauta</strong><p>{escape(limitation)}</p></aside></div>
    <section><h2>Continue explorando</h2><div class="related">{''.join(f'<a class="category-card" href="/pautas/{t[0]}/"><span>{escape(CATEGORIES[t[2]].upper())}</span><h3>{escape(t[1])}</h3><p>{escape(t[4])}</p></a>' for t in related)}</div></section></article>{NOTICE}'''

def about():
    return f'''<section class="section">{heading("03 / SOBRE", "Uma experiência de leitura.", "MicroBlog é um projeto pessoal de Michaela Galbiati, inspirado na proposta original de um blog de ciência e saúde.")}
    <div class="about-grid"><article class="callout"><h2>Uma interface editorial</h2><p>A versão atual apresenta cinco temas em páginas próprias com categorias, busca, leitura crítica e marcações de leitura.</p></article>
    <article class="callout"><h2>Conteúdo conceitual</h2><p>Não há artigos médicos revisados, diagnóstico ou tratamento. Os exemplos mostram como estruturar uma pauta para eventual avaliação especializada.</p></article>
    <article class="callout"><h2>Privacidade na sessão</h2><p>As buscas, filtros e marcações são mantidos localmente durante a sessão da aba. Não há backend, cadastro, coleta de dados pessoais ou serviço de atendimento. Você pode limpar os filtros e as marcações quando desejar.</p></article></div><a class="button" href="/pautas/">Explorar pautas</a></section>{NOTICE}'''

def write_page(path, title, main, active):
    html = re.sub(r"<title>.*?</title>", f"<title>{escape(title)} | MicroBlog</title>", TEMPLATE)
    html = re.sub(r'<main id="content">[\s\S]*?</main>', lambda _: f'<main id="content">{main}</main>', html, count=1)
    html = html.replace(' aria-current="page"', '', 1)
    html = html.replace(f'<a href="{active}">', f'<a href="{active}" aria-current="page">', 1)
    dest = OUT / path / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for name in ("index.html", "portfolio.css", "app.js", "LICENSE"):
    shutil.copy2(ROOT / name, OUT / name)
write_page("pautas", "Pautas editoriais", catalog(), "/pautas/")
write_page("marcadas", "Pautas marcadas", marked(), "/marcadas/")
write_page("sobre", "Sobre", about(), "/sobre/")
for topic in TOPICS:
    write_page(f"pautas/{topic[0]}", topic[1], detail(topic), "/pautas/")
files = [f for f in OUT.rglob("*") if f.is_file()]
print(f"Built {len(files)} files in {OUT} ({sum(f.stat().st_size for f in files):,} bytes)")
