# MicroBlog

Projeto pessoal de Michaela Galbiati, inspirado no blog original de ciência, saúde e bem-estar. A versão atual é um **protótipo editorial multipágina**, preservando os cinco temas históricos e suas seções sem republicar textos clínicos ou mídias antigas.

Não é portal médico, aconselhamento, ferramenta de diagnóstico ou atendimento. As pautas demonstrativas mostram como organizar um conteúdo e avaliar referências antes de eventual revisão profissional; não contêm recomendações clínicas.

## Páginas

O build gera nove páginas HTML independentes, com links reais e acesso direto:

- `/`: início e linhas editoriais.
- `/pautas/`: catálogo com busca e filtros por seção.
- `/pautas/probioticos/`, `/pautas/vacinas/`, `/pautas/higiene-das-maos/`, `/pautas/burnout/`, `/pautas/antibioticos/`: páginas de detalhe, questão orientadora, estrutura de pauta, leitura crítica e limites.
- `/marcadas/`: lista de leitura da sessão.
- `/sobre/`: escopo e privacidade.

A busca, o filtro e as marcações são mantidos localmente na sessão da aba (sessionStorage); podem ser limpos nos respectivos controles. Nenhum dado é coletado ou enviado a serviços externos. As páginas e conteúdos são acessíveis mesmo sem JavaScript, exceto pelos recursos interativos.

## Executar

Requer Python 3, sem dependências JavaScript externas:

```bash
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
```

Acesse http://localhost:8000. Publique **somente** a pasta `dist/`.

## Estrutura

- `index.html`: página inicial e template de navegação compartilhada.
- `portfolio.css`: layout responsivo e ilustrações geométricas.
- `app.js`: busca, filtros e marcações em sessão local.
- `scripts/build.py`: gera as páginas e copia apenas os recursos necessários.
- `tests/smoke.py`: valida as nove páginas e navegação em Chromium.

Páginas, bibliotecas e mídias históricas foram preservadas no Git, mas não fazem parte do artefato.

## Testar

Com o servidor em execução:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```

Opcionalmente defina `BASE_URL` ou `CHROMIUM_PATH`.

## Licença

Código sob [MIT](LICENSE). Mídias históricas não integram esta publicação; materiais de terceiros permanecem sujeitos às respectivas condições de uso.
