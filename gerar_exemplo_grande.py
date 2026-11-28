"""Gera o exemplo sintético de 200 páginas e 1.000 links distintos."""
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix, save_npz

from pagerank import carregar_adjacencia


PAGINAS = 200
LINKS = 1_000
SEMENTE = 20261124
ARQUIVO = Path(__file__).resolve().parent / "dados" / "exemplo-200-paginas-1000-links.npz"


def gerar_exemplo():
    rng = np.random.default_rng(SEMENTE)
    destinos = []
    for origem in range(PAGINAS):
        populares = rng.choice(9 if origem < 10 else 10, size=3, replace=False)
        if origem < 10:
            populares += populares >= origem
        comuns = 10 + rng.choice(PAGINAS - 10 - (origem >= 10), size=2, replace=False)
        if origem >= 10:
            comuns += comuns >= origem
        destinos.extend([*populares, *comuns])
    origens = np.repeat(np.arange(PAGINAS), 5)
    adjacencia = csr_matrix(
        (np.ones(LINKS, dtype=np.float64), (origens, destinos)),
        shape=(PAGINAS, PAGINAS),
    )
    return adjacencia


if __name__ == "__main__":
    adjacencia = gerar_exemplo()
    assert adjacencia.shape == (PAGINAS, PAGINAS)
    assert adjacencia.nnz == LINKS
    recebidos = np.asarray(adjacencia.sum(axis=0)).ravel()
    assert recebidos[:10].sum() == 600
    assert recebidos[10:].sum() == 400
    assert recebidos[:10].min() > 5 * recebidos[10:].max()
    save_npz(ARQUIVO, adjacencia)
    recarregada = carregar_adjacencia(ARQUIVO)
    assert (recarregada != adjacencia).nnz == 0
    print(f"Salvo e validado: {ARQUIVO.name} — {PAGINAS} páginas, {LINKS} links; semente {SEMENTE}.")
