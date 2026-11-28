# Visualização do PageRank

Projeto JavaScript separado do notebook: **Sigma.js 3.0.2 + Graphology 0.25.4**, com Vite 8.3.8. Python lê os arquivos CSR `.npz` e calcula as pontuações com Gauss-Seidel do PyAMG. Não é necessário abrir ou executar o notebook.

## Executar

Requer Node.js 20.19+ na série 20.x, ou 22.12+ e Python com NumPy, SciPy e `pyamg==5.4.1`.

Nesta pasta:

```bash
npm install
npm run dev
```

Abra o endereço local mostrado pelo Vite. O ambiente `.venv` da raiz do repositório é detectado automaticamente. Para usar outro Python:

```bash
PAGERANK_PYTHON=/caminho/do/python npm run dev
```

`npm run build` verifica e empacota o frontend; `npm run preview` serve esse pacote com a mesma integração Python. Abrir `dist/index.html` diretamente não executa a API.

## Usar na demonstração

- Alterne entre **Rede original**, **Com C → B** e **200 páginas · 1.000 links**.
- O cenário sintético mantém dez sites conhecidos em destaque, com 60% dos links recebidos. Os nomes são ilustrativos; os links são fictícios.
- Todas as páginas e todos os links são enviados e desenhados, sem recorte nem limite que descarte conexões.
- Selecionar uma página no grafo ou no ranking apenas destaca entradas em laranja e saídas em azul. As outras páginas e conexões continuam visíveis, nas mesmas posições. A seleção também preserva a câmera.
- Clique no fundo para limpar o destaque. Arraste os nós para reposicioná-los; arraste o fundo para mover a câmera e role para aproximar. **Centralizar** restaura a câmera.
- O tamanho do nó acompanha sua pontuação. O índice no painel corresponde à linha/coluna do NPZ.
- As arestas são desenhadas em SVG sobre o Sigma. Links recíprocos usam retas paralelas e pontas menores nas redes com mais de 20 páginas. Não há descarte de links pela proximidade dos nós.

O cálculo usa Gauss-Seidel do PyAMG, α=0,85, personalização uniforme, início em `v`, `float64`, resíduo auxiliar na norma 1 ≤ 1e−10 e limite de 10.000 varreduras. Páginas sem saída são preservadas. Python lê os NPZ e calcula o ranking; o navegador não altera links nem recalcula pontuações durante as interações.

`dados.py` lê os três cenários de `../dados/` e retorna o grafo completo em memória, sem gravar JSON de rede. Atualizar o navegador relê os arquivos e recalcula as pontuações. As versões anteriores de 1.000 e 10.000 páginas permanecem em disco, fora do seletor.

## Validação

Os testes Python comparam todas as arestas do cenário de 200 páginas com o NPZ, verificam que cada grau de entrada e saída corresponde às conexões enviadas, conferem os dez destaques no topo e validam os pequenos exemplos com solução direta independente.

```bash
.venv/bin/python -m unittest discover -s trabalho-final/visualizacao -p 'test_*.py'
```

O frontend é verificado com `npm run build`. Não foi feito benchmark de desempenho. O código do notebook permanece autocontido e não foi alterado nesta etapa.

Validação desta versão: dois testes Python e build passaram. No navegador, selecionar a página 149 manteve as coordenadas de todas as 1.000 arestas, sem nenhuma oculta. A tela confirmou rede completa e manteve os demais nós visíveis. Jacobi e Gauss-Seidel convergiram com resíduo original inferior a 1e−9 e diferença entre as pontuações na norma 1 inferior a 1e−9.
