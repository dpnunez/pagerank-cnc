# Redes de exemplo

## 200 páginas e 1.000 links

Arquivo ativo: `exemplo-200-paginas-1000-links.npz`.

- Adjacência SciPy CSR 200 × 200 em `float64`: linha = origem, coluna = destino, valor 1 = link existente.
- Índices de 0 a 199; exatamente 1.000 links dirigidos distintos, sem autolinks. Links recíprocos são permitidos.
- Cada página tem 5 links de saída: 3 para destinos distintos entre os dez destaques e 2 para páginas comuns distintas, sempre excluindo a própria origem.
- Os dez destaques recebem 600 links no total (60%); as outras 190 páginas recebem 400. Não há páginas sem saída nem isoladas.
- Os índices 0–9 representam Wikipedia, YouTube, Google, GitHub, Stack Overflow, Reddit, Amazon, Instagram, LinkedIn e Netflix, respectivamente. São nomes ilustrativos: a rede e os links são fictícios.
- Geração reproduzível com `numpy.random.default_rng`, semente **20261124**, NumPy **2.5.3**. O NPZ armazena apenas a adjacência, independente do amortecimento.

Na raiz do repositório:

```bash
.venv/bin/python trabalho-final/gerar_exemplo_grande.py
```

O comando recria e valida o arquivo, incluindo a leitura de volta e a divisão 600/400 dos links. Os exemplos anteriores ficam preservados em disco, mas o seletor da visualização usa apenas este cenário e os dois exemplos de cinco páginas.

A interface carrega todos os 200 nós e 1.000 links, sem recorte. Selecionar uma página só destaca as conexões, sem ocultar ou reposicionar o grafo. O upload no Colab é manual.
