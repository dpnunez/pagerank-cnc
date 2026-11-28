# Trabalho final — PageRank por sistemas lineares

## Objetivo e contexto

Produzir um trabalho de Cálculo Numérico Computacional da UFPel, para a graduação em Ciência da Computação, sobre como transformar uma rede de páginas e links em um sistema linear e interpretar sua solução como um ranking.

Trabalhe em português brasileiro. A narrativa central é:

**páginas e links → grafo → equações → sistema linear → pontuações → ranking.**

Use preferencialmente Jacobi e Gauss-Seidel, estudados na disciplina. A escolha final deve ser fundamentada na pesquisa. Não acrescente métodos ou funcionalidades sem necessidade para esse objetivo.

**Decisão de escopo do usuário:** neste trabalho, não implemente os algoritmos numéricos manualmente. Use rotinas de bibliotecas que executem explicitamente os métodos escolhidos. Esta orientação específica prevalece, neste diretório, sobre a orientação geral da disciplina de implementar os métodos solicitados.

## Entrega e público

- Apresentação entregue em PDF, contendo problema, explicação breve da abordagem numérica, solução e link da implementação.
- O enunciado permite 15 minutos e até 5 integrantes. Planejar aproximadamente 10 minutos de exposição e reservar o restante para demonstração da interface de páginas e links. Decisão do usuário: mostrar apenas a aplicação rodando com os exemplos prontos, sem live coding.
- Explicar brevemente onde os métodos numéricos entram, sem dedicar a apresentação a ensinar suas fórmulas ou derivações.
- Priorizar explicações simples, visuais e concretas. O público deve compreender o que está sendo feito e por quê.
- Explicar o fator de amortecimento antes das equações: probabilidade de seguir links versus reiniciar a navegação, motivo do reinício e interpretação do valor escolhido. Diferenciar esse mecanismo do tratamento de páginas sem links de saída.
- Aprofundamento matemático é permitido na pesquisa e na documentação técnica, mas não deve determinar o nível de detalhe dos slides.

## Fonte principal e evidências

DEL CORSO, G. M.; GULLÍ, A.; ROMANI, F. *Fast PageRank Computation via a Sparse Linear System*. Internet Mathematics, v. 2, n. 3, p. 251–273, 2005.

- DOI: https://doi.org/10.1080/15427951.2005.10129108
- Preprint: https://arpi.unipi.it/bitstream/11568/188123/4/IM.pdf

Leia o texto completo antes de atribuir conclusões ao artigo. Se o acesso falhar, registre a limitação. Distinga a numeração de páginas do preprint daquela da versão publicada.

Use fontes primárias adicionais somente quando contribuírem para o trabalho. Registre referência, link, seção ou página e qual afirmação ela sustenta. Consulte as fontes pertinentes da disciplina disponíveis em `../documentos/` enquanto este projeto estiver dentro da pasta da disciplina. Esse caminho é apenas uma referência de pesquisa; a implementação e o notebook não devem depender dele.

Diferencie explicitamente:

- o que o artigo-base demonstra;
- o que outras fontes demonstram;
- as hipóteses e propostas do nosso experimento;
- os resultados efetivamente executados por nós.

Não afirme que o Google usa Jacobi, Gauss-Seidel ou Quadratic Extrapolation em produção sem evidência direta. Diferencie PageRank de um mecanismo completo de busca. Para afirmações sobre uso atual, verifique fontes primárias atuais.

Não atribua a um método isolado ganhos obtidos por combinações de reordenação, métodos por blocos ou outras otimizações. Nosso trabalho será uma reprodução simplificada, salvo decisão explícita de ampliar o escopo.

## Trabalho em etapas

Execute a etapa solicitada pelo usuário. A existência deste documento não autoriza iniciar automaticamente pesquisa, implementação e apresentação de uma só vez.

Ao encerrar uma etapa, registre no próprio artefato produzido as conclusões, decisões, limitações e pendências necessárias para continuar. Evite arquivos de acompanhamento que apenas dupliquem essas informações.

### 1. Pesquisa e definição de escopo

Entregue uma pesquisa fundamentada que inclua:

1. O problema resolvido pelo PageRank e por que contar links recebidos não basta.
2. Objetivo, contribuições e métodos efetivamente avaliados no artigo-base.
3. Leitura orientada das seções, equações, figuras e tabelas prioritárias.
4. Um único exemplo pequeno, de aproximadamente 4 a 6 páginas, desenvolvido dos links ao sistema linear e ao ranking.
5. Papel de Jacobi e Gauss-Seidel e justificativa de sua aplicação.
6. Síntese dos dados, métricas, condições e limitações dos experimentos publicados.
7. Título provisório, pergunta central, experimento mínimo e decisões pendentes antes de implementar.
8. Proposta de narrativa e distribuição do tempo da apresentação.

No exemplo, use nomes como “Página A” e “Página B”, números pequenos e frases concretas. Mostre como cada página distribui sua importância, como as pontuações dependem umas das outras e como reunir essas dependências em equações.

Separe **explicação para apresentar**, intuitiva e visual, de **nota técnica para implementar**, com hipóteses e detalhes. Autovetores, cadeias de Markov e raio espectral não devem ser pré-requisitos para compreender a explicação destinada ao público.

### 2. Implementação e validação

Desenvolva a menor solução que reproduza o exemplo definido na pesquisa, usando bibliotecas para os algoritmos numéricos. Identifique as rotinas, os métodos efetivamente executados, os parâmetros e as versões utilizadas. Não apresente um solver genérico como Jacobi ou Gauss-Seidel sem verificar qual algoritmo ele executa.

- Desenvolva e execute localmente em Python, com `float64` por padrão.
- Mantenha a representação das páginas e dos links exclusivamente em arquivos `.npz` externos ao código Python, no formato esparso CSR do SciPy, inclusive para o exemplo pequeno e os grafos sintéticos do benchmark. Use `scipy.sparse.save_npz` e `scipy.sparse.load_npz`, sem formatos alternativos JSON ou JSONL.
- Armazene a matriz de adjacência: linha = origem, coluna = destino, valor 1 = link existente, em `float64`. As páginas são identificadas pelos índices de 0 a n−1. Preserve o tamanho n×n mesmo quando houver páginas isoladas; páginas sem saída têm linha vazia. Calcule a matriz de transição e o sistema após carregar, mantendo o arquivo de entrada independente do amortecimento.
- O gerador de dados sintéticos deve salvar o grafo em arquivo, registrando os parâmetros e a semente usados. Separe geração, leitura e montagem da matriz do tempo de resolução dos métodos; se medir o tempo total, identifique suas parcelas.
- Produza notebook compatível com Google Colab, com todo o código necessário e os arquivos de dados usados incluídos na entrega. Use caminhos relativos configuráveis e documente o upload manual dos arquivos para o Colab. Não embuta uma rede grande em células Python.
- Valide formato CSR, dimensões quadradas não vazias, estrutura e índices válidos, valores unitários finitos, ausência de entradas duplicadas e autolinks antes de montar o sistema. Não descarte entradas inválidas silenciosamente. Preserve páginas sem saída e páginas isoladas. Mantenha carregamento e montagem esparsos, sem construir uma matriz densa intermediária para grafos grandes.
- Execute todas as células em ordem e salve as saídas relevantes. O upload e a execução no Colab serão manuais pelo usuário; não use MCP para operar o Colab.
- Use as rotinas da biblioteca para as atualizações numéricas. O código próprio deve cuidar da montagem do sistema, das chamadas, da verificação da convergência, do registro do histórico e da apresentação dos resultados, sem reimplementar as fórmulas de atualização dos métodos.
- Organize esse código em funções reutilizáveis que retornem pontuações, histórico e estado de convergência. Chamadas de uma iteração por vez são permitidas para registrar o histórico e avaliar o critério de parada.
- Declare aproximação inicial, tolerância, norma do resíduo e limite de iterações. Atingir o limite não comprova convergência.
- Valide entradas e trate falhas com mensagens claras.
- Registre o histórico completo no artefato técnico; selecione apenas o necessário para a apresentação.
- Faça verificação independente por uma rotina de solução distinta da usada no método avaliado e por substituição no sistema original. Bibliotecas serão usadas tanto na solução quanto na validação; a independência deve vir da abordagem de verificação.
- Confira pontuações não negativas, normalização e consistência do ranking, respeitando a formulação escolhida.

Resolva estes cuidados técnicos antes de implementar:

- convenção consistente de linhas e colunas e correspondência com a notação do artigo;
- fator de amortecimento e vetor de personalização;
- tratamento de páginas sem links de saída e autolinks;
- necessidade de normalização após resolver o sistema;
- condições de convergência e papel da diagonal;
- distinção entre a iteração usual do PageRank e Jacobi: não assuma equivalência sem verificar as hipóteses;
- distinção entre métodos escalares e variantes reversas, por blocos ou com reordenação.

Não arredonde cálculos intermediários. Identifique toda simplificação em relação ao artigo. Tempos e ganhos só podem ser relatados após medição; comparações devem usar condições equivalentes e explicitar armazenamento denso ou esparso.

### 3. Interface e demonstração

Priorize uma interface mínima para visualizar páginas, links e pontuações, reaproveitando a implementação numérica. **Tecnologia escolhida pelo usuário:** JavaScript com Sigma.js para apresentar os grafos interativos no navegador, com Graphology como estrutura do grafo. Python permanece responsável pelos cálculos e pela leitura dos arquivos `.npz`. Implemente a interface quando essa etapa for solicitada.

- A visualização deve ser interativa, com referência de experiência no grafo do Obsidian: zoom, deslocamento da visão ao arrastar o fundo e reposicionamento de nós por arraste. Permita selecionar uma página para consultar sua pontuação e destacar suas conexões. Mover um nó visualmente não altera links nem recalcula o ranking.
- Preserve `.npz` em CSR como formato dos arquivos de rede. A interface pode receber do Python uma representação em memória do grafo exibido, sem exigir arquivos alternativos de rede. Registre a correspondência entre os índices do arquivo e os nós exibidos.
- Diferencie o grafo completo usado no cálculo do recorte exibido. Para redes grandes, limite e identifique os nós e links enviados à interface; exiba as pontuações calculadas na rede completa e não recalcule PageRank apenas no recorte sem indicar a mudança de problema. Não prometa visualização fluida de milhões de páginas sem medição no ambiente real.

Escolha poucas alterações verificadas previamente: adicionar ou remover um link, mudar seu destino e comparar quantidade de links recebidos com pontuação. Não prometa efeitos no ranking sem testar o exemplo.

Demonstre os exemplos prontos na aplicação, sem live coding. Mantenha uma tabela ou captura reproduzível dos resultados para apresentação caso a aplicação falhe.

Grafos maiores, benchmarks e recursos adicionais só entram se ajudarem a responder à pergunta central e couberem no tempo disponível.

### 4. Apresentação e entrega

Construa a narrativa a partir da pesquisa e dos resultados realmente executados:

1. Problema e motivação.
2. Exemplo visual de páginas e links.
3. Transformação dos links em equações.
4. Construção e resolução do sistema linear.
5. Interpretação do ranking.
6. Demonstração, conclusão, limitações e referências.

Evite slides dedicados a demonstrações matemáticas ou derivações de Jacobi e Gauss-Seidel. Use a precisão técnica nos bastidores para sustentar uma explicação clara.

Selecione somente gráficos e tabelas essenciais. Inclua o link real da implementação quando existir; não invente endereço nem publique arquivos sem solicitação.

Antes da entrega, confira a coerência entre grafo, equações, código, pontuações, interface e slides. Renderize e inspecione visualmente o PDF, conferindo legibilidade, referências e links. Ensaie a exposição e a demonstração para respeitar o limite total.

## Organização

Mantenha os arquivos deste trabalho dentro deste repositório. Crie diretórios de pesquisa, código, notebooks, figuras ou apresentação apenas quando a etapa concreta precisar deles. Não versione ambientes virtuais, caches ou credenciais.

Este `AGENTS.md` orienta o trabalho; evidências, resultados e decisões específicas devem ficar nos artefatos de cada etapa. Instruções atuais do usuário prevalecem sobre este documento.
