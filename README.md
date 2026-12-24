# MicroBlog

Projeto pessoal de Michaela Galbiati, inspirado no blog original de ciência, saúde e bem-estar. A versão modernizada é um **protótipo editorial de interface**: conserva as cinco pautas e respectivas seções originais, substituindo textos clínicos e mídias históricas por exemplos de organização de conteúdo.

Não é um portal médico, fonte clínica, aconselhamento, ferramenta de diagnóstico ou atendimento. As pautas demonstrativas não fornecem recomendações de saúde ou informações clínicas verificadas.

## Experiência

- Vitrine responsiva com cinco pautas editoriais.
- Busca sem distinção de maiúsculas e acentos, combinada com filtro por seção.
- Expansão nativa e acessível das pautas.
- Marcações de leitura apenas durante a sessão da página, sem persistência.
- Sem formulário, dados pessoais, cadastro, mídia ou serviços externos.

## Executar

Requer Python 3; não depende de bibliotecas JavaScript:

```bash
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
```

Acesse http://localhost:8000.

## Estrutura

- `index.html`: vitrine e conteúdo editorial demonstrativo.
- `portfolio.css`: layout responsivo e ilustrações geométricas.
- `app.js`: busca, filtros e marcações temporárias de leitura.
- `scripts/build.py`: exporta apenas os quatro arquivos necessários para `dist/`.
- `tests/smoke.py`: valida a experiência no Chromium.

Páginas antigas, bibliotecas e mídias históricas foram preservadas no Git, mas não são carregadas ou publicadas no artefato. O ponto de entrada atual é `dist/index.html`.

## Testar

Com o servidor em execução:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```

Opcionalmente defina `BASE_URL` ou `CHROMIUM_PATH`.

## Licença

Código sob [MIT](LICENSE). Mídias históricas não integram esta publicação, e materiais de terceiros permanecem sujeitos às respectivas condições de uso.
