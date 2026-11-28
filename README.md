# PageRank: dos links ao ranking

Trabalho final de Cálculo Numérico Computacional da UFPel. Dos links de uma rede ao sistema linear e ao ranking, usando Jacobi e Gauss-Seidel do PyAMG.

- [Notebook no Google Colab](https://colab.research.google.com/drive/1Twdurj7B7BQtlEmeirg4-q6XzERacmcz?usp=sharing)
- [Apresentação em PDF](apresentacao/pagerank-apresentacao.pdf)
- [Notebook autocontido](pagerank.ipynb)
- [Instruções da demonstração interativa](visualizacao/README.md)
- [Pesquisa e referências](pesquisa.md)

## Executar localmente

Na raiz deste repositório, com Python 3 e Node.js na versão indicada em `visualizacao/README.md`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy scipy pandas matplotlib pyamg==5.4.1 jupyter
jupyter notebook pagerank.ipynb
```

Para a demonstração, em outro terminal:

```bash
cd visualizacao
npm ci
npm run dev
```

No Colab, a execução é manual: envie `dados/exemplo-cinco-paginas.npz`, crie a pasta `dados` e coloque o arquivo nela, preservando o caminho usado no notebook.

## Entrega

Envie `entrega.txt` e `apresentacao/pagerank-apresentacao.pdf`. O PDF contém 11 slides; a aplicação interativa requer o servidor local. Os dados `.npz` são pequenos e acompanham o código. Ambientes virtuais, dependências instaladas, builds, caches e arquivos compactados ficam fora do Git. Não adicione arquivos maiores que 10 MiB sem revisar a necessidade.
