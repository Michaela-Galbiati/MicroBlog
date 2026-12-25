"""Original educational articles; source links accompany each text."""
SOURCES = {
 "asm": ("American Society for Microbiology — What Counts as a Microbe?", "https://asm.org/articles/2021/april/what-counts-as-a-microbe"),
 "curriculum": ("ASM — Updated microbiology curriculum guidelines (2024)", "https://journals.asm.org/doi/full/10.1128/jmbe.00126-24"),
 "nih": ("NIH — Microbiome research overview", "https://research.nih.gov/research-at-nih/microbiome"),
 "hmp": ("NHGRI — Human Microbiome Project (2019)", "https://www.genome.gov/about-nhgri/Director/genomics-landscape/june-6-2019-Human-Microbiome_Project"),
 "noaa": ("NOAA — What are phytoplankton?", "https://oceanservice.noaa.gov/facts/phyto.html"),
 "web": ("NOAA — Aquatic food webs", "https://www.noaa.gov/education/resource-collections/marine-life/aquatic-food-webs"),
 "who": ("OMS — Antimicrobial resistance", "https://www.who.int/news-room/fact-sheets/detail/antimicrobial-resistance"),
 "meta": ("NHGRI — Metagenomics", "https://www.genome.gov/genetics-glossary/Metagenomics"),
 "dna": ("NHGRI — DNA Sequencing Fact Sheet", "https://www.genome.gov/about-genomics/fact-sheets/DNA-Sequencing-Fact-Sheet"),
 "archaea": ("Woese, Kandler e Wheelis — Towards a natural system of organisms (1990)", "https://doi.org/10.1073/pnas.87.12.4576"),
 "nitrogen": ("Embrapa Agrobiologia — Fixação biológica de nitrogênio em soja", "https://www.embrapa.br/web/agrobiologia/busca-de-solucoes-tecnologicas/-/produto-servico/3780/fixacao-biologica-de-nitrogenio-em-soja"),
 "soil": ("USGS — Exploring the role of cryptic nitrogen fixers (2022)", "https://www.usgs.gov/centers/forest-and-rangeland-ecosystem-science-center/news/exploring-role-cryptic-nitrogen-fixers"),
 "probiotic": ("NIH/NCCIH — Probiotics: usefulness and safety", "https://www.nccih.nih.gov/health/probiotics-usefulness-and-safety"),
 "phage": ("Bacteriophage Diversity in the North Sea (1998)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC106618/"),
 "methane": ("Model Organisms To Study Methanogenesis (2023)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10448791/"),
}
CATEGORIES = {
 "bacterias": ("Bactérias", "Células pequenas, metabolismos diversos e relações com o ambiente.", "bacteria"),
 "fungos": ("Fungos", "Leveduras, hifas e transformações da matéria orgânica.", "fungus"),
 "virus": ("Vírus", "Partículas infecciosas, hospedeiros e ecologia viral.", "virus"),
 "arqueias": ("Arqueias", "Um domínio de vida que ampliou a compreensão da evolução.", "archaea"),
 "protistas": ("Protistas e microalgas", "Eucariotos microscópicos e as cadeias alimentares aquáticas.", "algae"),
 "microbioma": ("Microbioma", "Comunidades microbianas que habitam organismos e ambientes.", "microbiome"),
 "ambiente": ("Ambiente e pesquisa", "Ciclos de nutrientes, genômica e descoberta científica.", "environment"),
 "saude": ("Saúde e sociedade", "Entendendo a relação entre microrganismos e saúde pública.", "health"),
}
# slug, title, section, deck, concept, [(heading, paragraph)], takeaway, source IDs
ARTICLES = [
 ("microbioma-humano","O ecossistema invisível que habita nosso corpo","microbioma","A pele, a boca e o intestino não são mundos isolados: cada um abriga comunidades próprias de microrganismos.","Microbioma humano",[
 ("Um endereço para cada comunidade","O corpo humano oferece ambientes com condições muito diferentes. A pele tem características distintas das mucosas, e o intestino contém regiões com recursos e níveis de oxigênio próprios. Por isso, as comunidades microbianas de cada local não são necessariamente iguais."),
 ("Muito além das bactérias","Também fazem parte desses ecossistemas fungos, vírus e arqueias. A composição da comunidade varia entre pessoas e ao longo da vida. Em conjunto, seus processos metabólicos podem interagir com a digestão, a produção de moléculas e a resposta imunológica."),
 ("O que a ciência consegue concluir","O Human Microbiome Project ajudou a descrever a diversidade microbiana humana usando dados genômicos. A presença de uma espécie associada a uma condição de saúde, porém, não prova que ela seja sua causa. Estudos de intervenção e mecanismos biológicos são necessários para separar associação de causalidade.")
 ],"Microbioma é uma comunidade, não uma lista fixa de micróbios bons ou ruins.",["nih","hmp"]),
 ("bacterias","Bactérias: uma célula, muitas formas de vida","bacterias","De esferas a bastonetes, as bactérias representam uma enorme diversidade de formas e modos de obter energia.","Cocos e bacilos",[
 ("A arquitetura de uma bactéria","Bactérias têm organização celular sem um núcleo delimitado por membrana. Possuem material genético, ribossomos e uma membrana celular. Muitas também têm parede celular, cuja composição pode variar."),
 ("A forma não conta a história inteira","Cocos são arredondados, bacilos alongados e algumas bactérias apresentam formas curvas ou espiraladas. A aparência ao microscópio fornece pistas, mas espécies diferentes podem ter morfologias semelhantes."),
 ("Parceiras da vida cotidiana","Seu papel não se restringe às doenças. Há bactérias associadas a plantas, outras que participam da decomposição e outras que habitam animais. As funções que exercem dependem das características de cada organismo e do contexto ecológico.")
 ],"Uma mesma forma microscópica pode corresponder a organismos muito diferentes.",["asm","curriculum"]),
 ("rizobios","Rizóbios: uma parceria entre bactérias e raízes","bacterias","A fixação biológica do nitrogênio é um exemplo concreto da importância dos microrganismos na agricultura brasileira.","Bradyrhizobium",[
 ("O desafio do nitrogênio","Apesar da abundância do gás nitrogênio no ar, plantas não conseguem incorporá-lo diretamente. Certos microrganismos convertem esse elemento em formas que podem entrar no metabolismo dos seres vivos."),
 ("Uma associação de mão dupla","Na soja, bactérias do gênero Bradyrhizobium podem se associar às raízes. Os nódulos são estruturas relacionadas a essa parceria: a planta fornece recursos energéticos e recebe compostos nitrogenados."),
 ("Pesquisa com impacto no Brasil","A Embrapa investiga e desenvolve tecnologias associadas à fixação de nitrogênio. O princípio biológico ajuda a compreender alternativas à adubação mineral; seu desempenho depende da cultura, das características do solo e do ambiente.")
 ],"A agricultura também depende de interações biológicas que não vemos a olho nu.",["nitrogen"]),
 ("biofilmes","Biofilmes: quando microrganismos vivem em comunidade","bacterias","A vida microbiana muitas vezes se organiza em grupos aderidos a superfícies, com propriedades coletivas.","Biofilmes",[
 ("Uma cidade em miniatura","Em um biofilme, células se associam a uma superfície e a uma matriz de substâncias produzidas pela própria comunidade. Essa estrutura pode reunir diferentes espécies."),
 ("Vizinhos com condições distintas","Mesmo em um espaço pequeno, pode haver diferenças de recursos disponíveis entre regiões. Isso influencia a atividade e o comportamento das células. O biofilme não é simplesmente um conjunto de células iguais."),
 ("Onde eles aparecem","Biofilmes são estudados em ambientes aquáticos, solos e contextos de saúde, além de instalações industriais. A investigação procura entender como a organização coletiva afeta a relação entre microrganismos e seu ambiente.")
 ],"O comportamento de uma população microbiana não é necessariamente igual ao de uma célula isolada.",["curriculum","asm"]),
 ("leveduras","Leveduras: os fungos que transformam açúcares","fungos","O pão e a pesquisa em genética compartilham uma protagonista microscópica: a levedura.","Saccharomyces cerevisiae",[
 ("Fungos de uma só célula","Leveduras são fungos unicelulares, com núcleo e outras estruturas internas típicas dos eucariotos. Saccharomyces cerevisiae é uma espécie conhecida por aplicações na alimentação e na ciência."),
 ("A transformação metabólica","Durante a fermentação alcoólica, leveduras transformam açúcares em produtos que incluem dióxido de carbono e etanol. O gás explica parte da expansão observada na massa do pão."),
 ("Uma janela para a biologia celular","A levedura também é um organismo-modelo: estudar seus genes e processos celulares ajuda a formular hipóteses sobre outros eucariotos. Semelhanças evolutivas não significam que todos os resultados possam ser transferidos diretamente para seres humanos.")
 ],"Uma levedura é um fungo, não uma bactéria.",["curriculum","dna"]),
 ("fungos-filamentosos","Fungos filamentosos: redes que reciclam matéria","fungos","Hifas e micélios revelam uma forma de crescimento que conecta fungos à reciclagem de nutrientes.","Hifas e micélio",[
 ("Além dos cogumelos","Muitos fungos crescem como filamentos chamados hifas. A rede formada por esses filamentos é o micélio, que pode se estender por um substrato sem ser perceptível a olho nu."),
 ("A decomposição","Fungos liberam substâncias que auxiliam a transformação da matéria orgânica em compostos menores. Muitos participam da reciclagem de elementos no ambiente e compartilham esse papel com bactérias e outros organismos."),
 ("Uma diversidade de relações","Existem fungos decompositores, espécies que se associam a plantas e espécies capazes de causar doenças. Essas categorias descrevem relações ecológicas e não uma propriedade universal do grupo.")
 ],"A rede microscópica de um fungo pode ter grande importância ecológica.",["asm","web"]),
 ("virus","Vírus são seres vivos? Entenda o debate","virus","Nem toda entidade estudada pela microbiologia é uma célula: os vírus ocupam uma posição especial.","Vírus e células",[
 ("O que constitui um vírus","Vírus possuem material genético protegido por estruturas de proteínas; alguns têm também envelope lipídico. Diferentemente de bactérias e fungos, não apresentam uma organização celular completa."),
 ("Dependência do hospedeiro","Eles dependem da maquinaria de células hospedeiras para produzir novas partículas. Fora das células, não realizam de modo independente os processos metabólicos característicos de organismos celulares."),
 ("Uma questão de definição","Vírus evoluem, possuem informação genética e interagem com populações vivas. Ao mesmo tempo, não apresentam autonomia metabólica. A resposta à pergunta sobre serem vivos depende dos critérios usados para definir vida.")
 ],"Na microbiologia, a diferença entre célula e partícula viral é fundamental.",["asm","curriculum"]),
 ("bacteriofagos","Bacteriófagos: os vírus das bactérias","virus","A relação entre vírus e bactérias também ajuda a explicar a dinâmica das comunidades aquáticas.","Fagos",[
 ("Hospedeiros diferentes","Bacteriófagos são vírus que infectam bactérias. Essa relação acrescenta uma camada invisível às interações microbianas em um ecossistema."),
 ("O papel no oceano","Pesquisas de ambientes marinhos encontraram grande diversidade de fagos e seus hospedeiros. Ao influenciar populações bacterianas, vírus também podem interferir na circulação de matéria orgânica."),
 ("Por que estudar a diversidade","Um levantamento clássico no Mar do Norte examinou pares de fagos e bactérias e mostrou a variedade das relações encontradas mesmo em uma região. Isso ajuda a explicar por que a diversidade viral precisa ser considerada em estudos de ecologia.")
 ],"Bacteriófagos são vírus, não espécies de bactéria.",["phage"]),
 ("arqueias","Arqueias: um domínio de vida além das bactérias","arqueias","A comparação molecular revelou uma linhagem de organismos celulares que não podia ser encaixada apenas entre as bactérias.","Archaea",[
 ("A descoberta","Trabalhos de Carl Woese e colaboradores mostraram que organismos aparentemente semelhantes ao microscópio podiam apresentar diferenças evolutivas profundas. A proposta de 1990 descreveu os domínios Bacteria, Archaea e Eucarya."),
 ("Sem núcleo, mas não iguais","Arqueias e bactérias não possuem núcleo membranoso, mas diferem em aspectos de sua organização molecular. Algumas características arqueanas relacionadas à informação genética se aproximam das observadas em eucariotos."),
 ("Além de ambientes extremos","Arqueias são encontradas em ambientes variados, inclusive comunidades microbianas de animais e sedimentos. Nem todas vivem em condições extremas; o grupo é muito mais diverso do que a imagem popular sugere.")
 ],"A aparência de uma célula não basta para determinar sua posição evolutiva.",["archaea","curriculum"]),
 ("metanogenicas","Arqueias metanogênicas e o ciclo do carbono","arqueias","Algumas arqueias produzem metano como parte de seu metabolismo, conectando a microbiologia ao ciclo planetário do carbono.","Metanogênese",[
 ("Um metabolismo particular","A metanogênese é um processo metabólico associado a determinadas arqueias. O metano é um dos produtos desse conjunto de processos de obtenção de energia."),
 ("Onde isso importa","Em sedimentos e outros ambientes com pouco ou nenhum oxigênio, comunidades de microrganismos contribuem para transformar matéria orgânica. Arqueias metanogênicas podem participar dessa cadeia de transformações."),
 ("A relação com o clima","Como o metano é um gás de efeito estufa, entender as populações que o produzem e o consomem interessa à biogeoquímica e à ciência climática. A quantidade liberada depende de várias interações ambientais, não apenas da presença de uma espécie.")
 ],"O metabolismo microscópico faz parte dos grandes ciclos do planeta.",["methane"]),
 ("protozoarios","Protozoários: movimento e alimentação em uma célula","protistas","Amebas e ciliados mostram como eucariotos unicelulares podem apresentar comportamentos complexos.","Amebas e ciliados",[
 ("Um termo histórico","Protozoários é uma denominação tradicional para um conjunto diverso de eucariotos predominantemente unicelulares. Não representa necessariamente um único ramo evolutivo."),
 ("Locomoção e interação","Amebas podem mudar sua forma por extensões celulares; ciliados possuem estruturas móveis chamadas cílios. Essas adaptações ajudam nas interações com o ambiente."),
 ("Parte da teia alimentar","Muitos protistas se alimentam de microrganismos ou partículas de matéria orgânica. Ao transformar e transferir recursos, participam de redes ecológicas que ligam o mundo microscópico a organismos maiores.")
 ],"Uma célula eucariótica pode realizar funções surpreendentemente variadas.",["asm","curriculum","web"]),
 ("fitoplancton","Fitoplâncton: a floresta microscópica dos oceanos","protistas","Organismos fotossintetizantes à deriva sustentam grande parte das cadeias alimentares aquáticas.","Diatomáceas e dinoflagelados",[
 ("Uma base de energia","Muitas microalgas e cianobactérias do fitoplâncton usam luz para converter carbono inorgânico em matéria orgânica. A fotossíntese também libera oxigênio em diversos grupos."),
 ("Formas de extraordinária diversidade","Diatomáceas têm estruturas de sílica com geometrias notáveis; muitos dinoflagelados possuem flagelos. Esses exemplos ilustram como tipos diferentes de organismos ocupam o ambiente aquático."),
 ("Quando a abundância muda","A distribuição desses microrganismos responde à disponibilidade de luz e nutrientes e às condições da água. Algumas florações podem produzir toxinas e são acompanhadas por programas de monitoramento ambiental.")
 ],"O fitoplâncton reúne organismos diversos e não é sinônimo de uma única espécie.",["noaa"]),
 ("microbios-do-solo","O solo está vivo: o trabalho invisível dos microrganismos","ambiente","De raízes a folhas em decomposição, processos microbianos conectam os ciclos de nutrientes à vida vegetal.","Ecologia do solo",[
 ("Um mosaico de habitats","O solo contém partículas minerais, matéria orgânica, água e espaços com ar. Essa estrutura cria microambientes distintos que podem favorecer diferentes comunidades."),
 ("A reciclagem de nutrientes","Bactérias e fungos participam da decomposição e da transformação de elementos químicos. Certos microrganismos também contribuem à fixação biológica de nitrogênio em regiões associadas a raízes e matéria em decomposição."),
 ("O que ainda se investiga","Estudos do USGS destacam que origens menos conhecidas de fixação de nitrogênio, como organismos associados a madeira e crostas biológicas, podem variar muito entre ecossistemas. Medir essas contribuições é importante para entender mudanças ambientais.")
 ],"Solo não é apenas suporte físico: também abriga redes de interações biológicas.",["soil","nitrogen"]),
 ("metagenomica","Metagenômica: lendo comunidades pelo DNA","ambiente","Em vez de estudar uma espécie por vez, pesquisadores analisam o material genético de comunidades inteiras.","Genômica ambiental",[
 ("Uma amostra, muitas histórias","Uma amostra ambiental pode conter DNA de numerosos organismos. A metagenômica busca investigar as sequências genéticas presentes nesse conjunto misturado."),
 ("O que a informação revela","Com análises computacionais, sequências podem ser relacionadas a referências conhecidas ou agrupadas para investigar diversidade e potenciais funções biológicas. É possível estudar comunidades mesmo quando muitos integrantes não são facilmente cultivados em laboratório."),
 ("O que uma sequência não prova","Detectar uma sequência associada a uma função não demonstra automaticamente que ela esteja ativa. A interpretação depende das características da amostra, das bases de referência e de evidências complementares.")
 ],"DNA ajuda a identificar possibilidades biológicas; atividade precisa de outras evidências.",["meta","dna","hmp"]),
 ("probioticos","Probióticos, prebióticos e microbiota: três conceitos diferentes","microbioma","Termos usados em alimentos, suplementos e pesquisa têm significados distintos e não são intercambiáveis.","Probióticos",[
 ("Organismos e recursos","Probióticos são microrganismos vivos cuja utilização está associada a um benefício demonstrado em condições específicas. Prebióticos são componentes utilizados seletivamente por microrganismos do hospedeiro. Microbiota é o conjunto de organismos de um ambiente."),
 ("O nível da linhagem","Linhagens diferentes de uma mesma espécie podem ter efeitos distintos. Resultados de pesquisa associados a uma preparação não podem ser generalizados automaticamente para qualquer produto que contenha microrganismos."),
 ("Como interpretar a evidência","Nem todo alimento fermentado possui evidência de benefício probiótico, e pesquisas não equivalem a indicação clínica individual. A avaliação de benefícios e riscos exige considerar a preparação, o contexto e a população estudada.")
 ],"O nome de uma espécie não garante um efeito clínico.",["probiotic"]),
 ("antibioticos","Resistência antimicrobiana: evolução em escala microscópica","saude","A resistência é uma característica de populações microbianas, não de uma pessoa.","Resistência antimicrobiana",[
 ("O que significa resistência","A resistência ocorre quando microrganismos deixam de responder de modo esperado a medicamentos destinados a combatê-los. Em bactérias, a resistência a antibióticos pode comprometer opções terapêuticas."),
 ("O olhar evolutivo","Populações possuem variações e podem mudar com o tempo. A seleção de variantes resistentes é um exemplo de processo evolutivo que tem consequências importantes em saúde pública."),
 ("Uma questão coletiva","A OMS trata a resistência como um desafio que envolve saúde humana, saúde animal, ambiente, vigilância epidemiológica e acesso a cuidados. O tema não se resume ao comportamento de um indivíduo.")
 ],"Antibiótico é uma categoria de medicamento; a resistência pertence ao microrganismo.",["who"]),
]
SOURCES.update({
 "biofilm": ("ASM — New Technologies for Studying Biofilms (2015)", "https://journals.asm.org/doi/10.1128/microbiolspec.mb-0016-2014"),
 "vaccines": ("OMS — How do vaccines work?", "https://www.who.int/news-room/feature-stories/detail/how-do-vaccines-work"),
 "hands": ("CDC — About Handwashing", "https://www.cdc.gov/clean-hands/about/index.html"),
})
ARTICLES = [(*a[:-1], ["biofilm","curriculum"]) if a[0]=="biofilmes" else a for a in ARTICLES]
ARTICLES += [
 ("vacinas","Vacinas e a memória do sistema imunológico","saude","Como a exposição controlada a informações de agentes infecciosos ajuda o corpo a reconhecer ameaças.", "Antígenos",[
 ("Reconhecer o diferente","O sistema imunológico identifica estruturas moleculares chamadas antígenos. Algumas estão presentes em microrganismos e partículas virais e podem ser reconhecidas por respostas celulares e anticorpos."),
 ("Uma memória biológica","As vacinas apresentam antígenos ou informações que permitem sua produção no organismo. O objetivo é promover uma resposta adaptativa que possa ser reativada em exposições futuras ao agente correspondente."),
 ("Prevenção e pesquisa","A proteção pode variar entre vacinas, doenças e populações. Estudos científicos e sistemas de vigilância avaliam efeitos e segurança. A microbiologia, a imunologia e a epidemiologia atuam juntas nessa área.")
 ],"A vacinação utiliza princípios de reconhecimento e memória imunológica.",["vaccines"]),
 ("higiene-das-maos","O caminho dos microrganismos entre mãos e superfícies","saude","A microbiologia das superfícies ajuda a compreender como agentes infecciosos podem circular no cotidiano.","Transmissão microbiana",[
 ("Contato e circulação","Alguns microrganismos e partículas virais podem ser transferidos em contatos entre pessoas, objetos e superfícies. O risco de infecção depende do agente, do contexto e das condições de exposição."),
 ("Comunidades não são contaminação automática","A pele possui sua própria microbiota. Encontrar microrganismos na superfície da pele não significa, por si só, que exista uma doença ou que todos os organismos sejam nocivos."),
 ("Reduzir a transferência","Instituições de saúde pública pesquisam e comunicam práticas de higiene que ajudam a limitar a circulação de agentes infecciosos. A lavagem com água e sabão contribui para remover materiais e microrganismos da superfície das mãos.")
 ],"A presença de vida microscópica é normal; a transmissão de agentes infecciosos é uma questão específica.",["hands","nih"]),
]
