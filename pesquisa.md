# Dos links ao ranking: PageRank com sistemas lineares

Pesquisa e definição de escopo do trabalho final de Cálculo Numérico Computacional — UFPel.

**Data:** 24/11/2026. **Etapa:** pesquisa. **Título provisório:** o título acima.

**Pergunta central:** como transformar links entre páginas em um sistema linear e usar Jacobi e Gauss-Seidel, por bibliotecas, para calcular e interpretar um ranking?

**Recomendação:** um único exemplo de cinco páginas, resolução de um sistema equivalente ao PageRank e normalização ao final. Comparar precisão, resíduo e número de iterações; preparar uma alteração de link que mude a liderança. O objetivo é explicar uma aplicação dos métodos da disciplina, sem reproduzir os benchmarks de escala web.

## 1. Escopo, acesso às fontes e natureza das evidências

O texto das 19 páginas do preprint de Del Corso, Gullí e Romani [1] foi lido integralmente, incluindo referências. O arquivo é datado de 18/04/2005 e numerado de 1 a 19. **Todas as páginas indicadas neste documento para [1] são do preprint**, nunca da versão publicada, cuja referência bibliográfica informa p. 251–273. Não existe aqui uma correspondência presumida entre essas paginações.

O repositório institucional [2] identifica o preprint como acesso aberto e a versão editorial como restrita. A página da revista foi consultada [3], mas o texto editorial não foi obtido. O acesso automatizado à imagem das páginas do preprint e seu download local falharam; a leitura integral disponível foi da camada textual. Por isso, aparentes erros de fórmulas são registrados como divergências da extração e não como erratas editoriais confirmadas. As equações usadas no nosso exemplo foram verificadas independentemente.

| Categoria | O que este documento contém |
|---|---|
| Evidência do artigo-base | Formulação, métodos e dados publicados, com localização em [1] |
| Outra fonte primária | Contexto histórico de Brin e Page [4]; APIs oficiais do PyAMG [5–6] |
| Material da disciplina | Métodos, critérios e comparação nas aulas [7–10] |
| Proposta nossa | Grafo de cinco páginas, parâmetros, protocolo e roteiro |
| Resultado executado por nós | Solução direta do exemplo, verificação racional e checagens numéricas descritas na seção 8 |
| Ainda não executado | Comparação iterativa via PyAMG, notebook final, interface, apresentação e ensaio |

**Decisão atual do usuário:** não implementar manualmente os algoritmos. Usar bibliotecas para Jacobi, Gauss-Seidel e solução de referência. Essa decisão também está registrada no `AGENTS.md` desta pasta. Montagem do modelo, acompanhamento de resíduo, histórico e interpretação continuam sendo responsabilidade do trabalho.

## 2. Explicação para apresentar

### 2.1 Problema e motivação

Queremos atribuir uma pontuação a cada página de uma rede. Contar os links recebidos responde quantas páginas apontam para ela, mas não considera a importância dessas páginas nem como elas repartem sua contribuição.

Uma página com um único destino encaminha toda a contribuição dos seus links para esse destino. Uma página com dois destinos reparte essa contribuição entre eles. Como a importância de quem aponta também depende da rede, as pontuações precisam ser calculadas em conjunto. Essa é a intuição apresentada por Brin e Page, §2.1.1–2.1.2 [4].

O resultado mede **importância segundo esse modelo de links**. Não prova qualidade do conteúdo, veracidade ou relevância para uma pergunta específica. PageRank é um componente de uma abordagem de busca; o artigo histórico também descreve indexação, texto e processamento de consultas, §2 e §4 [4]. Nosso trabalho não construirá um buscador.

### 2.2 Uma frase para cada passagem da narrativa

| Passagem | Explicação destinada ao público |
|---|---|
| Páginas → grafo | Cada página vira um ponto; cada link vira uma seta. |
| Grafo → contribuição | Cada página divide sua contribuição pelos destinos dos seus links. |
| Contribuição → equações | A pontuação de uma página depende das pontuações de quem aponta para ela. |
| Equações → sistema | Reunimos essas dependências para encontrar valores compatíveis entre si. |
| Sistema → solução | Jacobi e Gauss-Seidel atualizam aproximações até o sistema ficar satisfeito dentro da tolerância. |
| Solução → ranking | Normalizamos as pontuações e ordenamos as páginas. |

A explicação pública não exige autovetores, cadeias de Markov ou raio espectral. Esses conceitos podem aparecer em perguntas e nas notas técnicas.

### 2.3 Amortecimento: seguir um link ou reiniciar a navegação

**Conceito obrigatório na apresentação, antes das equações.** Imagine uma pessoa navegando entre as páginas. A cada passo, ela pode seguir um dos links da página atual ou escolher uma página da rede para recomeçar, mesmo sem existir um link direto até ela. O fator de amortecimento `α` controla essa mistura. [1, §3, equação (1)]

No nosso exemplo, `α=0,85`: há 85% de probabilidade de seguir a regra dos links e 15% de reiniciar. Como a escolha do reinício é uniforme entre cinco páginas, cada uma recebe uma parcela de `0,15/5=0,03` na equação da pontuação. Esses números são probabilidades do modelo, não estatísticas medidas de navegação.

O reinício permite sair de grupos de páginas que só apontam umas para as outras. Também dá chance de visitar páginas sem links de entrada, como D. Sem ele, o resultado pode depender de onde a navegação começou, e uma atualização iterativa pode oscilar em ciclos. Com `0<α<1` e personalização positiva em todas as páginas, o modelo tem uma distribuição de equilíbrio única e a iteração usual converge.

Quanto maior `α`, maior o peso dos links. Quanto menor `α`, maior o peso da escolha de reinício; com personalização uniforme, as pontuações se aproximam da distribuição uniforme quando `α` tende a zero. O valor 0,85 é uma escolha do nosso experimento, não uma exigência matemática nem uma garantia de ranking ideal.

**Página sem saída é outro cuidado:** quando a página atual não tem links, precisamos definir um destino mesmo no ramo de seguir links. Neste trabalho, essa escolha também segue a personalização uniforme. Por isso, a parcela de reinício `0,03` e a parcela recebida da página E são termos diferentes nas equações.

**Fala sugerida:** “O modelo não supõe que a pessoa siga links para sempre. Em cada passo, ela tem 85% de chance de seguir um link e 15% de escolher uma página para recomeçar. Essa chance de recomeçar evita que a navegação fique presa num grupo fechado e permite alcançar qualquer página.”

## 3. Artigo-base: contribuição e leitura orientada

### 3.1 Síntese da contribuição

O artigo transforma PageRank em sistema esparso, preservando o tratamento de páginas sem saída. Compara Power, Jacobi, Gauss-Seidel, Reverse Gauss-Seidel e variantes por blocos com reordenações. O Teorema 4.2 estabelece a solução por sistema seguida de normalização. Os maiores ganhos combinam blocos e reordenação; não são resultados de Gauss-Seidel isolado. [1, §3–7]

### 3.2 Mapa de leitura

| Localização em [1] | Prioridade e finalidade |
|---|---|
| §1–2, p. 1–3 | Contexto e notação |
| §3, p. 3–4, equações (1)–(4) | Essencial: formular o modelo |
| §4, p. 4–6, Figuras 1–2, Teorema 4.2 | Essencial: páginas sem saída e sistema equivalente |
| §4.1, p. 6–8, Teorema 4.3 | Apoio: condicionamento |
| §5, p. 8–12, equações (7)–(8), Figuras 3–7 | Apoio: distinguir métodos escalares, blocos e reordenações |
| §6, p. 13–17, Figuras 8–11 | Essencial: avaliar evidência experimental |
| §7 e referências, p. 14, 17–19 | Limites das conclusões e rastreamento bibliográfico |

As Figuras 8–9 são tabelas; a numeração e a posição decorrem da diagramação do preprint. Para os slides, priorizar a formulação e o exemplo próprio. As provas e a taxonomia completa ficam como apoio.

### 3.3 Registro compacto do experimento publicado

**Fonte:** [1, §6, p. 13–15, Figuras 8–9].

| Item | Registro |
|---|---|
| Dados | Nutch; aproximadamente 24 milhões de páginas, 100 milhões de links, 3 milhões de páginas sem saída |
| Máquina | Pentium IV, 3 GHz, 2 GB RAM, 512 KB L2 |
| Parada | Diferença absoluta entre vetores sucessivos, tolerância `10⁻⁷`; Power ajustado a posteriori para comparação |
| Métricas | Segundos, Mflops, iterações |
| Referência, Figura 8 | Power/T: 3454 s; 33093 Mflops; 152 iterações |
| Comparação escalar, Figura 8 | GS/T: 1774 s; 19957 Mflops; 92 iterações |
| Combinação por blocos, Figura 9 | LBR/BTJB: 246 s; 11617 Mflops; 73 iterações |
| Menor tempo da Figura 9 | LBR/IaBTJB: 245 s; 11624 Mflops; 72 iterações |
| Custo excluído | Reordenação |

**Limites da nossa leitura:** não identificamos no texto experimental extraído o valor numérico de amortecimento, o vetor inicial, o vetor de personalização nem a norma exata da diferença de parada. Não preencher essas lacunas por suposição. Jacobi é discutido no texto e na Figura 10, sem coluna própria nas tabelas. [1, §6]

O resumo e a conclusão anunciam reduções de 65% em Mflops e 92% em tempo [1, p. 1 e 17]. **Análise nossa:** com os valores acima, a redução de LBR/BTJB em relação a Power/T é aproximadamente 64,90% em operações e 92,88% em tempo. Mantemos separados os percentuais anunciados e os recalculados; os mínimos de operações e de tempo correspondem a combinações diferentes. Esses cálculos não são medições nossas e não permitem prever ganho num grafo de cinco páginas. O hardware histórico, a implementação esparsa, o critério de parada e a exclusão do pré-processamento impedem comparar esses segundos diretamente com uma execução atual.

## 4. Nosso exemplo: cinco páginas dos links ao ranking

### Arquivo de entrada e separação entre dados e código

**Requisito definido pelo usuário:** usar exclusivamente `.npz` para as redes, pequenas ou grandes, mantendo os dados fora do código Python. O exemplo desta pesquisa está em [dados/exemplo-cinco-paginas.npz](dados/exemplo-cinco-paginas.npz), salvo por `scipy.sparse.save_npz` como matriz esparsa CSR comprimida. O arquivo anterior foi substituído.

O arquivo contém a **matriz de adjacência**, com linha = origem, coluna = destino e valor 1 = link existente, em `float64`. Não contém a matriz de transição normalizada nem o sistema dependente de α. As páginas são identificadas pelos índices de 0 a n−1; no exemplo, 0, 1, 2, 3 e 4 correspondem respectivamente às páginas A, B, C, D e E. A dimensão n×n preserva as páginas isoladas; linhas vazias representam páginas sem saída.

O carregamento padrão será:

```python
from scipy.sparse import load_npz

# Caminho relativo à pasta do notebook; configurável para outro conjunto de dados.
adjacencia = load_npz("dados/exemplo-cinco-paginas.npz")
```

Antes de calcular, validar formato CSR, matriz quadrada não vazia, estrutura e índices válidos, valores unitários finitos, ausência de entradas duplicadas e diagonal nula. Não descartar entradas inválidas silenciosamente. Manter a correspondência dos índices na solução e na exibição. A normalização das linhas deve preservar as linhas vazias, sem divisão por zero.

O mesmo formato e fluxo de carregamento atenderão ao exemplo explicativo e aos grafos sintéticos do benchmark. O gerador deverá salvar a matriz esparsa por `save_npz` e registrar tamanho, regra de geração e semente no artefato do experimento. Leitura, geração e montagem do sistema terão custos separados do tempo de resolução. O código da seção 8 permanece como registro da checagem matemática desta pesquisa; a implementação final deverá construir o sistema a partir do arquivo, em vez de copiar a matriz daquele bloco.

**Validação da conversão executada:** o arquivo foi reaberto por `load_npz` com SciPy 1.18.1 e NumPy 2.3.5. Foram conferidos formato CSR, tipo `float64`, dimensão 5×5, seis links, linha vazia de E e igualdade das ligações com o exemplo original. A solução calculada a partir do arquivo preservou as pontuações da seção 4.6, com diferença absoluta abaixo de `10⁻¹⁴` em relação às frações de referência. O notebook e o gerador de benchmark continuam pendentes.

**Escala:** CSR armazena os links existentes e os índices de linhas, com custo proporcional a páginas mais links. Gerar, carregar, normalizar e montar o sistema sem uma matriz densa intermediária. O `.npz` comprimido reduz armazenamento em disco, mas sua leitura ainda requer memória para a matriz descomprimida, vetores e possíveis cópias; a escala máxima precisa ser verificada no ambiente do benchmark.

**Entrega e Colab:** entregar notebook e arquivos de entrada identificados, com caminho relativo configurável. O usuário fará o upload manual de ambos. O código deverá emitir uma mensagem clara se o arquivo não existir; não depender de caminhos locais absolutos nem de uma geração de dados executada fora de ordem.

### 4.1 Dados e hipóteses

Este grafo foi escolhido por nós; não é reprodução da Figura 2 do artigo.

| Página | Links de saída | Como reparte sua contribuição | Links recebidos |
|---|---|---|---:|
| Página A | B | Tudo para B | 2: de B e C |
| Página B | A, C | Metade para A e metade para C | 1: de A |
| Página C | A | Tudo para A | 2: de B e D |
| Página D | C, E | Metade para C e metade para E | 0 |
| Página E | Nenhum | Redistribuição conforme a regra abaixo | 1: de D |

```mermaid
flowchart LR
    A["Página A"] --> B["Página B"]
    B --> A
    B --> C["Página C"]
    C --> A
    D["Página D"] --> C
    D --> E["Página E — sem saída"]
```

**Hipóteses propostas:**

- Rede estática, direcionada, sem pesos e sem links repetidos entre o mesmo par de páginas.
- Sem autolinks no exemplo e na primeira interface; entradas com autolink devem ser rejeitadas com mensagem clara.
- Ordem fixa A, B, C, D, E.
- Amortecimento `α = 0,85`, escolhido por nós. Significa seguir a regra dos links com probabilidade 85% e reiniciar segundo a personalização com probabilidade 15%.
- Personalização uniforme `v = (0,2; 0,2; 0,2; 0,2; 0,2)ᵀ`.
- Ao chegar à Página E, redistribuir uniformemente pelas cinco páginas, inclusive a própria E. Isso evita perder pontuação ou excluir E.
- Pontuações e pesos são adimensionais. Porcentagens representam participações no modelo, não tráfego real medido.

Não confundir os dois amortecimentos: `α` pertence ao modelo PageRank; o parâmetro `omega` do Jacobi da biblioteca pertence ao método numérico. Usaremos `omega = 1`.

### 4.2 Equações diretamente interpretáveis

Se `z_A, …, z_E` são as pontuações normalizadas, a parcela comum a cada página é

\[
t = \frac{1-\alpha}{5}+\frac{\alpha z_E}{5}
  = 0{,}03+0{,}17z_E.
\]

O primeiro termo representa os reinícios. O segundo distribui a contribuição da página sem saída. Os links reais fornecem as outras parcelas:

\[
\begin{aligned}
z_A &= t+0{,}425z_B+0{,}85z_C,\\
z_B &= t+0{,}85z_A,\\
z_C &= t+0{,}425z_B+0{,}425z_D,\\
z_D &= t,\\
z_E &= t+0{,}425z_D.
\end{aligned}
\]

Por exemplo: A recebe metade da contribuição de B e toda a contribuição de C, ambas multiplicadas por 0,85. D não recebe links, mas tem pontuação positiva porque o modelo permite reiniciar a navegação nela.

### 4.3 Nota técnica: convenção matricial

Seguimos a convenção de [1]: `P_ij` é a fração enviada **da página i para a página j**. Linhas representam origens; colunas, destinos. Uma linha não nula soma um. A linha de E permanece nula em `P`.

\[
P=\begin{bmatrix}
0&1&0&0&0\\
1/2&0&1/2&0&0\\
1&0&0&0&0\\
0&0&1/2&0&1/2\\
0&0&0&0&0
\end{bmatrix},\qquad
d=\begin{bmatrix}0\\0\\0\\0\\1\end{bmatrix}.
\]

`d` marca as páginas sem saída; não é o fator de amortecimento. Usamos vetores coluna e, portanto, transposta para somar as contribuições recebidas:

\[
z=\alpha P^Tz+\alpha v(d^Tz)+(1-\alpha)v.
\]

Essa expressão reúne as cinco equações anteriores. Equivalentemente,

\[
S z=(1-\alpha)v,\qquad S=I-\alpha P^T-\alpha vd^T.
\]

### 4.4 Sistema que será resolvido

Aplicaremos a formulação de [1, Teorema 4.2]:

\[
R y=v,\qquad R=I-\alpha P^T,\qquad
z=\frac{y}{\sum_i y_i}.
\]

Aqui `y` é uma variável auxiliar, não uma distribuição de probabilidade. Os valores de `y` podem ultrapassar um. Só `z`, após a normalização, é a pontuação final.

Para o nosso grafo, o sistema é

\[
\underbrace{\begin{bmatrix}
1&-0{,}425&-0{,}85&0&0\\
-0{,}85&1&0&0&0\\
0&-0{,}425&1&-0{,}425&0\\
0&0&0&1&0\\
0&0&0&-0{,}425&1
\end{bmatrix}}_{R}
\begin{bmatrix}y_A\\y_B\\y_C\\y_D\\y_E\end{bmatrix}
=\begin{bmatrix}0{,}2\\0{,}2\\0{,}2\\0{,}2\\0{,}2\end{bmatrix}.
\]

Ou, isolando cada incógnita:

\[
\begin{aligned}
y_A &= 0{,}2+0{,}425y_B+0{,}85y_C,\\
y_B &= 0{,}2+0{,}85y_A,\\
y_C &= 0{,}2+0{,}425y_B+0{,}425y_D,\\
y_D &= 0{,}2,\\
y_E &= 0{,}2+0{,}425y_D.
\end{aligned}
\]

**Interpretação para apresentar:** primeiro encontramos valores auxiliares que equilibram as contribuições. Depois dividimos cada valor pelo total para expressar o ranking em participações.

### 4.5 Por que a normalização recupera o modelo original

Esta é uma verificação algébrica nossa, que evita depender da fórmula de inversão discutida na seção 6.

Como cada linha de `P` soma `1-d_i`, vale `eᵀPᵀ = eᵀ-dᵀ`, sendo `e` o vetor de uns. Somando as equações de `Ry=v` e usando `eᵀv=1`:

\[
(1-\alpha)s+\alpha d^Ty=1,\qquad s=e^Ty.
\]

Dividindo por `s` e definindo `z=y/s`, obtemos

\[
\frac1s=1-\alpha+\alpha d^Tz.
\]

Por outro lado, `Ry=v` implica `z=αPᵀz+v/s`. A substituição da expressão anterior recupera exatamente a equação de `z` da seção 4.3. **A equivalência depende de usar o mesmo vetor `v` nos reinícios e na redistribuição das páginas sem saída.**

### 4.6 Resultado calculado e interpretação

Resultados de solução direta por `numpy.linalg.solve`, conferidos por substituição algébrica com frações exatas. Não são resultados de Jacobi ou Gauss-Seidel.

| Página | Links recebidos | Auxiliar `y` | Pontuação `z` | Participação | Posição |
|---|---:|---:|---:|---:|---:|
| A | 2 | 1,807424156774 | 0,357787691872 | 35,778769% | 1 |
| B | 1 | 1,736310533258 | 0,343710432186 | 34,371043% | 2 |
| C | 2 | 1,022931976635 | 0,202493957763 | 20,249396% | 3 |
| D | 0 | 0,200000000000 | 0,039590894094 | 3,959089% | 5 |
| E | 1 | 0,285000000000 | 0,056417024084 | 5,641702% | 4 |

O ranking é **A > B > C > E > D**. A Página B supera C apesar de receber menos links: recebe toda a contribuição de A, enquanto C recebe parcelas de B e D. Isso responde à motivação sem exigir um grafo grande.

Os valores são arredondados somente para exibição. A solução exata auxiliar é

\[
y=\left(\frac{9592}{5307},\frac{46073}{26535},
\frac{54287}{53070},\frac15,\frac{57}{200}\right)^T,
\qquad \sum_i y_i=\frac{3031}{600}.
\]

É possível verificar à mão: começar por `y_D=0,2`, obter `y_E=0,285` e substituir as expressões de B e C na equação de A. Nenhum método iterativo foi programado para obter esses números.

## 5. Nota técnica para implementar: métodos e bibliotecas

### 5.1 Por que Jacobi e Gauss-Seidel se aplicam

As aulas apresentam a decomposição `R=L+D+U` e a diferença entre atualizar com valores da rodada anterior ou aproveitar os já atualizados [7, slides 4–5 e 11]. Em nosso caso, a diagonal de `R` é unitária porque não há autolinks.

Para cada coluna `j`, como `P` tem entradas não negativas,

\[
|r_{jj}|-\sum_{i\ne j}|r_{ij}|
=1-\alpha\sum_i p_{ji}>0.
\]

As somas das linhas de `P` são zero ou um e `0<α<1`. Portanto, `R` é estritamente diagonalmente dominante por colunas: no exemplo, as margens são `(0,15; 0,15; 0,15; 0,15; 1)`. Isso fornece uma condição suficiente de convergência para os dois métodos. Não é necessário que a dominância seja por linhas; a primeira linha de `R`, por exemplo, não atende a esse critério.

Como apoio para o erro, `‖αPᵀ‖₁≤α<1`. A série geométrica matricial dá `‖R⁻¹‖₁≤1/(1-α)`. Se `r=v-Rỹ`, então

\[
\|y-\widetilde y\|_1\le\frac{\|r\|_1}{1-\alpha}.
\]

Para `α=0,85` e `‖r‖₁≤10⁻¹⁰`, o limite é aproximadamente `6,67×10⁻¹⁰` para o erro absoluto em `y`. É uma estimativa para o sistema auxiliar, não um valor medido de erro em cada pontuação normalizada. O resíduo pequeno deve ser acompanhado de verificação do resultado final.

Uma cota segura é `κ₁(R)≤(1+α)/(1-α)`. À medida que `α` se aproxima de um, essa cota piora. Não usaremos uma afirmação de igualdade universal sem verificar suas hipóteses.

### 5.2 Rotinas recomendadas e divisão de responsabilidades

**Proposta:** PyAMG para as iterações escalares de Jacobi e Gauss-Seidel; SciPy para armazenamento CSR; NumPy para vetores e verificação direta. O nome PyAMG não significa que usaremos um ciclo multigrid: serão chamadas apenas as rotinas escalares de relaxação.

A documentação e o código oficial confirmam as rotinas e os parâmetros [5–6]:

```python
from pyamg.relaxation.relaxation import jacobi, gauss_seidel

# Chamadas previstas; R_csr, y e v serão preparados no notebook.
jacobi(R_csr, y, v, iterations=1, omega=1.0)
gauss_seidel(R_csr, y, v, iterations=1, sweep="forward")
```

Esses exemplos representam alternativas, cada qual com seu próprio vetor inicial. As rotinas alteram `y` no lugar; o histórico precisa guardar cópias. `omega=1` seleciona Jacobi sem ponderação adicional; Gauss-Seidel será usado com a varredura direta padrão, sem SOR ou varredura simétrica.

| Responsabilidade | Execução prevista |
|---|---|
| Ler e validar páginas e links | Código do trabalho |
| Montar `P`, `d`, `v` e `R` | Código do trabalho com NumPy/SciPy |
| Atualizar as aproximações | Rotinas do PyAMG |
| Calcular resíduo, verificar parada e salvar histórico | Código do trabalho |
| Resolver por abordagem independente | `numpy.linalg.solve` |
| Normalizar, ordenar e interpretar | Código do trabalho |

A biblioteca foi verificada documentalmente, **ainda não instalada nem executada nesta pesquisa**. A próxima etapa deve testar compatibilidade e registrar as versões reais. Como PyAMG é uma dependência adicional, o notebook deverá ter uma célula inicial de instalação claramente identificada, seguida de imports; a versão será fixada após validar o ambiente. O upload e a execução no Colab serão manuais.

Embora o exemplo seja minúsculo, a proposta final passa a ser **CSR para os métodos iterativos**, por ser o formato da API escolhida. Matrizes densas serão usadas para exibição e para a referência direta. Isso substitui a sugestão inicial de usar apenas armazenamento denso; não se pretende demonstrar vantagem de desempenho com cinco páginas.

### 5.3 Jacobi não é automaticamente a iteração usual do PageRank

Com diagonal unitária, a expressão matemática de Jacobi para nosso sistema auxiliar é

\[
y^{(k+1)}=v+\alpha P^Ty^{(k)}.
\]

A iteração usual do PageRank normalizado é

\[
z^{(k+1)}=\alpha P^Tz^{(k)}+
\alpha v(d^Tz^{(k)})+(1-\alpha)v.
\]

As expressões têm variáveis e termos distintos. No nosso exemplo, iniciando ambos os vetores com componentes 0,2, o primeiro Jacobi auxiliar é `(0,455; 0,37; 0,37; 0,2; 0,285)`. Normalizado, resulta aproximadamente em `(0,270833; 0,220238; 0,220238; 0,119048; 0,169643)`. A primeira iteração usual resulta em `(0,319; 0,234; 0,234; 0,064; 0,149)`. Portanto, nem a normalização de cada passo produz automaticamente a mesma sequência.

Sem páginas sem saída e sem autolinks, usar o sistema `Rz=(1-α)v` faz Jacobi coincidir com a iteração usual, desde que os vetores iniciais sejam iguais. Com autolinks, a divisão por `r_ii=1-αp_ii` também precisa ser considerada. As fórmulas aqui servem à explicação e à verificação; não serão implementadas manualmente.

### 5.4 Protocolo mínimo proposto

| Decisão | Proposta para a etapa de implementação |
|---|---|
| Métodos | Jacobi e Gauss-Seidel escalares do PyAMG |
| Inicialização | `y⁽⁰⁾=v`, idêntica para ambos |
| Precisão | `float64` |
| Ordem | A, B, C, D, E, sem reordenação |
| Resíduo principal | `r_k=‖Ry⁽ᵏ⁾-v‖₁` |
| Parada | `r_k≤10⁻¹⁰`, com checagem também no estado inicial |
| Proteção | No máximo 10000 varreduras; limite atingido significa falha de convergência |
| Normalização | Apenas após resolver; cópias normalizadas podem ser usadas em visualizações |
| Histórico | `k`, cinco componentes de `y`, resíduo, variação relativa e decisão de parada |
| Métricas principais | Varreduras, resíduo final, erro contra referência e ranking |
| Tempo | Fora da conclusão principal; só relatar se houver protocolo e medição real |

Na variação relativa, explicitar o denominador `‖y⁽ᵏ⁾‖∞`; proteger o caso de norma zero. O critério decisivo será o resíduo, não apenas a diferença entre passos. Para cada método, usar uma cópia nova do mesmo estado inicial e contabilizar uma chamada `iterations=1` como uma varredura completa.

Validar páginas não vazias, destinos existentes, ausência de duplicatas e autolinks, valores finitos, `0<α<1` e personalização não negativa de soma um. Antes de chamar a biblioteca, verificar dimensões, tipos compatíveis e diagonal não nula. Depois, verificar finitude, positividade dentro da tolerância, soma final próxima de um e o resíduo do modelo original.

Não inferir que o método com menos varreduras terá menor tempo em qualquer implementação. Numa versão esparsa, a ordem de custo por varredura acompanha páginas e links armazenados; numa versão densa, há custo quadrático. O registro do histórico e a checagem do resíduo também têm custo.

## 6. Divergências e cuidados na leitura das fontes

### 6.1 Fórmula extraída da prova do Teorema 4.2

Na extração da equação (5), p. 6 do preprint [1], aparece um denominador `1/α + dᵀR⁻¹v`. Para `S=R-αvdᵀ`, a identidade algébrica correspondente requer o sinal de subtração:

\[
S^{-1}=R^{-1}+
\frac{\alpha R^{-1}vd^TR^{-1}}{1-\alpha d^TR^{-1}v}.
\]

Não corrigimos a fonte silenciosamente. Sem a imagem da página, a divergência permanece entre o texto extraído e a identidade verificada. No nosso exemplo, multiplicar `S` pela expressão com o sinal extraído produz erro em norma infinita de aproximadamente `9,45×10⁻²`, enquanto a expressão acima fica abaixo de `10⁻¹⁴` na checagem numérica. O procedimento recomendado não calcula inversas nem usa essa fórmula; a derivação por soma das equações da seção 4.5 é suficiente.

### 6.2 Equivalência de sequências

A discussão de [1, p. 6 e 13–14] aproxima Jacobi e Power. Essa comparação não autoriza afirmar igualdade de sequências sem especificar sistema, escala, tratamento de páginas sem saída e inicialização. Nosso contraexemplo de primeira iteração, seção 5.3, resolve esse cuidado para o grafo escolhido.

### 6.3 Convenções e frases que não devem ser generalizadas

No artigo de Brin e Page [4, §2.1.1], a expressão exibida usa termo constante `1-d` e o texto afirma soma um. Sem o fator uniforme `1/n`, essas escalas não coincidem em geral. O parágrafo intuitivo seguinte também descreve o papel de `d` de maneira incompatível com seu papel na fórmula. Neste trabalho, a convenção explícita é `α` para seguir links e `(1-α)v` para reiniciar, com soma de `z` igual a um. Não copiar as convenções históricas sem essa explicação.

A aula 11 [7, slide 14] apresenta uma regra aproximada sobre a rapidez de Gauss-Seidel. Para nosso trabalho, isso é motivação para comparar, não previsão de redução fixa ou garantia de tempo. A convergência será justificada para a matriz concreta, e o desempenho será medido apenas na etapa correspondente.

Não alegamos conhecimento sobre quais solvers o Google utiliza atualmente. O artigo de 2005 e o artigo histórico de 1998 não demonstram uso atual em produção. Também não incluímos Quadratic Extrapolation, variantes reversas, blocos ou BFS na implementação mínima.

## 7. Experimento mínimo e proposta de apresentação

### 7.1 Perguntas que o experimento deve responder

1. Os dois métodos de biblioteca recuperam as pontuações de referência dentro da tolerância?
2. Quantas varreduras cada um precisa sob as mesmas condições?
3. Por que B supera C apesar de receber menos links?
4. Como uma alteração de link muda a distribuição e o ranking?

A análise terá uma tabela de pontuações, uma tabela comparativa dos métodos e um gráfico de resíduo por varredura. O histórico completo ficará no notebook; os slides selecionarão apenas o necessário.

### 7.2 Uma alteração já verificada para a demonstração

Adicionar **C → B**, mantendo também C → A. C passa a repartir sua contribuição igualmente entre A e B. O fator 1/2 deve ser recalculado; não basta inserir um novo valor sem atualizar o link existente.

| Página | Antes | Depois de adicionar C → B |
|---|---:|---:|
| A | 0,357787691872 | 0,297394757101 |
| B | 0,343710432186 | 0,386091439043 |
| C | 0,202493957763 | 0,220505885678 |
| D | 0,039590894094 | 0,039590894094 |
| E | 0,056417024084 | 0,056417024084 |

**Resultado preliminar executado por solução direta:** B assume a liderança, com ranking B > A > C > E > D. A mudança na interface ainda não foi implementada. Os valores devem ser conferidos novamente pelo notebook final antes do ensaio.

Essa única alteração é suficiente para a demonstração mínima. Remoção e mudança de destino podem ficar para depois, caso ajudem na explicação e sobrem tempo e necessidade.

### 7.3 Roteiro de 15 minutos

| Tempo | Conteúdo | Evidência visual planejada |
|---|---|---|
| 0:00–1:00 | Pergunta e motivação | Contagem de links recebidos |
| 1:00–3:00 | Cinco páginas, divisão das contribuições e amortecimento | Grafo único; seguir links (85%) ou reiniciar (15%) |
| 3:00–5:00 | Dos links às equações e ao sistema | Uma equação destacada e matriz |
| 5:00–6:30 | Onde entram os métodos | Atualização por rodadas versus uso dos valores recentes |
| 6:30–8:30 | Solução e comparação | Pontuações, resíduo e varreduras realmente obtidas |
| 8:30–10:00 | Interpretação, limitações e referência | B versus C e conclusão |
| 10:00–13:00 | Demonstração | Rede inicial e adição C → B |
| 13:00–14:00 | Live coding curto | Alterar a lista de destinos de C e recalcular |
| 14:00–15:00 | Margem para transição e perguntas | Resultado estático de reserva |

O live coding deve mudar os dados do grafo e chamar as funções prontas. Não escrever o algoritmo durante a apresentação. Tecnologia da interface e ferramenta dos slides permanecem pendentes da etapa própria. Manter uma captura ou tabela dos dois estados como reserva.

### 7.4 Visualização interativa e integração com NPZ

**Requisito do usuário:** experiência semelhante ao grafo do Obsidian, com zoom, deslocamento da visão e arraste de nós. Selecionar uma página deverá mostrar sua pontuação e destacar suas conexões. O tamanho do nó poderá representar sua pontuação; a posição do nó é apenas uma escolha visual, sem significado no cálculo de PageRank.

**Decisão confirmada pelo usuário, ainda não implementada:** JavaScript com Sigma.js e Graphology no navegador para apresentar os grafos interativos; Python para carregar o `.npz`, montar o sistema, executar as rotinas numéricas e fornecer os dados da visualização. A documentação do Sigma descreve renderização WebGL, zoom, deslocamento da câmera e arraste de nós [11]. Um layout por forças, executado em worker, pode organizar os nós sem ocupar a thread principal da interface; Graphology fornece essa opção [12]. O objetivo é reproduzir a experiência de exploração, sem alegar usar a mesma tecnologia interna do Obsidian.

Fluxo proposto: **arquivo `.npz` → Python/SciPy → nós, links e pontuações do recorte em memória → navegador/Sigma.js**. O arquivo de rede continua sendo exclusivamente NPZ. A comunicação com a interface poderá serializar uma resposta em memória; não será necessário criar outro arquivo de rede nem implementar um leitor NPZ em JavaScript.

No exemplo pequeno, mostrar todas as páginas e links, com indicação do sentido dos links. Na rede grande, a proposta inicial é buscar uma página por índice e explorar seus vizinhos, com limites explícitos de nós e links. Quando um recorte for usado, informar o tamanho da rede completa e a quantidade exibida. A pontuação mostrada deve vir da solução na rede completa; calcular PageRank no recorte responderia a outro problema.

Arrastar um nó muda somente a posição visual. Adicionar ou remover um link muda os dados e exige novo cálculo. A disposição automática do grafo, sua renderização e as interações ficarão fora do tempo medido de resolução no benchmark.

Python com PyVis também permite gerar HTML interativo, mas a recomendação para uma interface própria é controlar a visualização diretamente em JavaScript. Não assumimos que WebGL ou NPZ garantam exibir um milhão de páginas e dez milhões de links simultaneamente: carregamento, memória, layout e interação precisam de validação. A proposta mantém o cálculo completo e uma exploração visual limitada, com orçamento de nós e links a definir na implementação.

## 8. Verificação executada nesta pesquisa

### 8.1 Código reproduzível da checagem direta

Este bloco valida a escolha do exemplo. Não é o notebook final nem implementa métodos iterativos. Foi executado localmente com Python 3.12.14 e NumPy 2.3.5 em `float64`. O cálculo racional independente usou `fractions.Fraction`, da biblioteca padrão.

```python
from fractions import Fraction as F
import numpy as np

alpha = 0.85
v = np.full(5, 0.2, dtype=np.float64)
P = np.array([
    [0,   1, 0,   0, 0],
    [0.5, 0, 0.5, 0, 0],
    [1,   0, 0,   0, 0],
    [0,   0, 0.5, 0, 0.5],
    [0,   0, 0,   0, 0],
], dtype=np.float64)
d = (P.sum(axis=1) == 0).astype(np.float64)
R = np.eye(5) - alpha * P.T
S = R - alpha * np.outer(v, d)
y = np.linalg.solve(R, v)
z = y / y.sum()
z_referencia = np.linalg.solve(S, (1 - alpha) * v)

# Substituição algébrica com aritmética racional exata.
a_exato = F(5995, 10000) / (1 - F(6683125, 10000000))
b_exato = F(1, 5) + F(17, 20) * a_exato
c_exato = F(57, 200) + F(17, 40) * b_exato
y_exato = [a_exato, b_exato, c_exato, F(1, 5), F(57, 200)]
z_exato = np.array([float(t / sum(y_exato)) for t in y_exato])

assert np.linalg.norm(R @ y - v, 1) < 1e-14
assert np.linalg.norm(S @ z - (1 - alpha) * v, 1) < 1e-14
assert np.allclose(z, z_referencia, rtol=0, atol=1e-14)
assert np.allclose(z, z_exato, rtol=0, atol=1e-14)
assert np.all(z > 0) and abs(z.sum() - 1) < 1e-14
assert z[1] > z[2]  # B recebe menos links do que C e a supera.

P_depois = P.copy()
P_depois[2] = [0.5, 0.5, 0, 0, 0]
y_depois = np.linalg.solve(np.eye(5) - alpha * P_depois.T, v)
z_depois = y_depois / y_depois.sum()
assert np.argmax(z_depois) == 1  # B passa a liderar.

print("Página | pontuação inicial | pontuação após C → B")
for pagina, antes, depois in zip("ABCDE", z, z_depois):
    print(f"{pagina} | {antes:.12f} | {depois:.12f}")
print("Resíduo auxiliar (norma 1):", np.linalg.norm(R @ y - v, 1))
print("Resíduo original (norma 1):",
      np.linalg.norm(S @ z - (1 - alpha) * v, 1))
```

**Saída da execução local:**

```text
Página | pontuação inicial | pontuação após C → B
A | 0.357787691872 | 0.297394757101
B | 0.343710432186 | 0.386091439043
C | 0.202493957763 | 0.220505885678
D | 0.039590894094 | 0.039590894094
E | 0.056417024084 | 0.056417024084
Resíduo auxiliar (norma 1): 1.6653345369377348e-16
Resíduo original (norma 1): 9.367506770274758e-17
```

Todos os `assert` do bloco passaram. Os últimos dígitos dos resíduos podem variar entre ambientes de álgebra linear.

### 8.2 O que a checagem comprova

Ela verifica a consistência entre links, matriz, equações, normalização e ranking. Resolver os dois sistemas com a mesma família de rotina direta é uma checagem de formulação; a substituição racional fornece a abordagem independente. Na próxima etapa, a comparação com as rotinas iterativas de biblioteca acrescentará a validação dos métodos escolhidos.

Não foram medidos tempos, ganhos de desempenho nem números de iterações dos métodos iterativos. Não existe resultado de Colab nesta etapa.

## 9. Decisões, limitações e próximo passo

### Decisões propostas já fundamentadas

- Reproduzir a formulação do sistema e a interpretação do ranking, sem reivindicar reprodução dos benchmarks.
- Manter o exemplo de cinco páginas desta pesquisa, com α=0,85 e personalização uniforme.
- Carregar todas as redes de `.npz` externo em CSR, usando o mesmo fluxo para o exemplo pequeno e o benchmark com dados sintéticos. O arquivo pequeno já foi convertido e validado; a integração com o notebook e o gerador ainda não foi implementada.
- Usar páginas sem saída para demonstrar um cuidado real de modelagem; não removê-las nem acrescentar autolink artificial.
- Resolver `Ry=v` e normalizar ao final; validar também a equação original de `z`.
- Executar Jacobi e Gauss-Seidel por PyAMG, sem implementar seus algoritmos manualmente, conforme decisão expressa do usuário.
- Usar CSR para as rotinas iterativas e solução densa direta como referência.
- Manter ordem fixa e critério por resíduo comum; não comparar métodos com tolerâncias ou inicializações diferentes.
- Apresentar uma única mudança de link verificada e manter o foco na pergunta central.

### Pendências antes ou durante a implementação

1. Instalar e testar PyAMG no ambiente local, confirmar a API da versão instalada e fixar as versões utilizadas.
2. Criar o notebook com todo o código necessário e entregar os arquivos `.npz` usados. Executar todas as células em ordem e salvar as saídas; nenhuma dependência dos documentos locais deve entrar na execução. Documentar os caminhos relativos e o upload manual dos dados no Colab.
3. Executar as duas rotinas com o protocolo definido e registrar seus históricos completos, inclusive o motivo da parada.
4. Conferir os resultados com as frações e a rotina direta, sem normalizar o vetor auxiliar no meio do método.
5. Implementar e validar a interface JavaScript/Sigma.js integrada ao Python quando essa etapa for solicitada. A tecnologia foi escolhida pelo usuário; ainda falta definir o orçamento do recorte visual, confirmar a versão das bibliotecas e medir a demonstração no ambiente real.
6. Conferir visualmente as fórmulas e tabelas do PDF-fonte se for obtida uma cópia acessível, especialmente antes de apresentar uma possível errata.

**Próximo artefato recomendado:** `pagerank.ipynb` nesta pasta, com modelo, chamadas de biblioteca, histórico, validação, análise e conclusão. Esse arquivo ainda não foi criado. A presente pesquisa encerra a etapa 1; não publica nem produz a apresentação final.

## 10. Referências e afirmações sustentadas

Fontes web consultadas em 24/11/2026. Materiais da disciplina consultados no repositório. As referências locais servem à pesquisa, não à execução futura do notebook.

Referências adicionais da visualização (recomendação, sem teste de desempenho executado):

- **[11] SIGMA.JS.** [Renderização](https://www.sigmajs.org/concepts/rendering/), [interações](https://www.sigmajs.org/how-to/interactivity/interactions-events/) e [arraste de nós](https://www.sigmajs.org/how-to/interactivity/drag-drop/). Sustentam renderização WebGL e recursos de câmera e interação. Conferir a API na versão instalada antes de implementar.
- **[12] GRAPHOLOGY.** [Layout ForceAtlas2](https://graphology.github.io/standard-library/layout-forceatlas2.html), seção Webworker. Sustenta a disponibilidade de organização por forças em worker; não demonstra desempenho para o tamanho pretendido neste projeto.

1. **DEL CORSO, G. M.; GULLÍ, A.; ROMANI, F.** *Fast PageRank Computation via a Sparse Linear System*. Internet Mathematics, v. 2, n. 3, p. 251–273, 2005. [DOI](https://doi.org/10.1080/15427951.2005.10129108). [Preprint lido, 19 páginas](https://arpi.unipi.it/bitstream/11568/188123/4/IM.pdf). Sustenta a formulação e a evidência do artigo: §3, equações (1)–(4); §4, Teorema 4.2; §4.1, condicionamento; §5, métodos e reordenações; §6, tabelas experimentais. Numeração de páginas neste documento: preprint.
2. **UNIVERSITÀ DI PISA.** [Registro institucional do artigo](https://arpi.unipi.it/handle/11568/188123). Sustenta identificação de autores, ano, DOI e distinção entre preprint aberto e versão editorial restrita; não substitui a leitura do texto.
3. **INTERNET MATHEMATICS.** [Página editorial do artigo](https://www.internetmathematicsjournal.com/article/1405-fast-pagerank-computation-via-a-sparse-linear-system). Sustenta identificação do periódico, volume, número e DOI. O ano 2005 segue a referência bibliográfica do trabalho; a página apresenta também uma data de interface diferente. Não usamos essa data de interface como evidência histórica.
4. **BRIN, S.; PAGE, L.** *The anatomy of a large-scale hypertextual Web search engine*. Computer Networks and ISDN Systems, v. 30, p. 107–117, 1998. [Registro oficial no Google Research](https://research.google/pubs/the-anatomy-of-a-large-scale-hypertextual-web-search-engine/). [Cópia do artigo consultada](https://users.eecs.northwestern.edu/~nickle/socNet/pagerank.pdf), §2.1.1–2.1.2, p. 4 do PDF de 20 páginas; §2 e §4 para distinguir ranking e sistema de busca. Fonte primária histórica; não sustenta alegações sobre produção atual.
5. **PYAMG.** [Documentação oficial de relaxação](https://pyamg.readthedocs.io/en/latest/generated/pyamg.relaxation.html). Sustenta a disponibilidade das famílias Jacobi e Gauss-Seidel. A documentação consultada é dinâmica; confirmar a versão na implementação.
6. **PYAMG.** [Código oficial de `relaxation.py`](https://github.com/pyamg/pyamg/blob/main/pyamg/relaxation/relaxation.py), funções `jacobi` e `gauss_seidel` e respectivas docstrings. Sustenta import, formato CSR, `iterations`, `omega`, `sweep` e atualização no lugar. Uso e compatibilidade local ainda pendentes de execução.
7. **FREITAS, L. A.** [Semana 5, Aula 11 — Gauss-Jacobi e Gauss-Seidel](../documentos/semana5-aula11-gauss-jacobi-e-gauss-seidel.md), slides 4–7 e 11–14. Sustenta decomposição, condições de convergência, parada e comparação dos métodos da disciplina.
8. **FREITAS, L. A.** [Semana 6, Aula 12 — Diretos × iterativos](../documentos/semana6-aula12-comparacao-e-sistemas-nao-lineares.md), slides 3–4. Sustenta discussão de escolha e custo; não é fonte de resultados experimentais nossos.
9. **FREITAS, L. A.** [Semana 1, Aula 1 — Introdução à análise numérica](../documentos/semana1-aula1-introducao-a-analise-numerica.md), slides 2–5. Sustenta separação entre modelagem, resolução, erro e custo.
10. **FREITAS, L. A.** [Plano de ensino 2026/2](../documentos/apresentacao-do-plano-de-ensino-2026-2.md), slides 2, 11–12 e 19. Sustenta contexto da disciplina e orientação de aprofundamento bibliográfico. O planejamento de 15 minutos e o formato de entrega seguem o `AGENTS.md` do trabalho; o enunciado original específico do trabalho final não foi localizado nesta pasta.
