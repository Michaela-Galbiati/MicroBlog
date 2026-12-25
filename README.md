# MicroBlog · Biodiversidade invisível

Revista digital de divulgação científica e projeto de portfólio de Michaela Galbiati. A edição de dezembro de 2026 reúne 18 textos originais sobre microrganismos e vírus, organizados em oito temas: bactérias, fungos, vírus, arqueias, protistas e microalgas, microbioma, ecologia/pesquisa e saúde pública.

Cada artigo tem seções de leitura, conceito central, referências científicas verificáveis e textos relacionados. O atlas, glossário, acervo pesquisável e galeria de cinco micrografias autênticas possuem páginas próprias. A busca funciona localmente, os modais de imagem preservam foco e navegação por teclado, e animações respeitam a preferência por movimento reduzido. Não há login, rastreamento, banco de dados ou envio de informações. Não é um portal médico nem uma publicação revisada por pares; os textos são sínteses educativas elaboradas com apoio de IA.

## Executar e testar
```sh
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
# em outro terminal
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```
O build gera somente HTML, CSS, JavaScript e as imagens explicitamente permitidas. O conteúdo histórico do repositório não é copiado. Publique exclusivamente `dist/`. Os antigos links de pautas continuam acessíveis como links de compatibilidade, sem marcações.

## Conteúdo e imagens
- Textos e referências: `scripts/articles.py`.
- Páginas, créditos, ilustrações esquemáticas e galerias: `scripts/build.py`.
- Micrografias: `images/`. As imagens foram redimensionadas e convertidas para WebP; as miniaturas podem ser recortadas via CSS. As páginas de detalhes/galeria preservam a imagem inteira e contêm créditos.
  - Diatomáceas: Gordon T. Taylor / NOAA Corps Collection, 1983; domínio público.
  - Leveduras: Masur / Wikimedia Commons, 2010; domínio público.
  - Bacteriófagos T4: AFADadcADSasd, 2017; CC BY 4.0.
  - Bacillus subtilis: Peter Highton, 1968; CC0.
  - Paramecium bursaria: Cucumberkvp; domínio público.

As licenças de cada imagem, e não a licença do código, regem sua reutilização; ver a galeria para os links originais e termos de atribuição. As ilustrações originais são identificadas como esquemáticas, não como imagens de microscópio.
