import unittest

import numpy as np
from scipy.sparse import load_npz

import dados


class TestVisualizacao(unittest.TestCase):
    def test_redes_e_pontuacoes(self):
        for arquivo, ordem in (("exemplo-cinco-paginas.npz", [0, 1, 2, 4, 3]),
                               ("exemplo-cinco-paginas-com-link-c-b.npz", [1, 0, 2, 4, 3])):
            caminho = dados.PASTA_DADOS / arquivo
            rede = dados.preparar_rede(caminho, arquivo)
            matriz = load_npz(caminho)
            self.assertEqual(rede["paginas"], 5)
            self.assertEqual(rede["links"], matriz.nnz)
            self.assertEqual(set(map(tuple, rede["arestas"])),
                             {(str(i), str(j)) for i, j in zip(*matriz.nonzero())})
            self.assertEqual([int(no["id"]) for no in sorted(rede["nos"], key=lambda no: -no["pontuacao"])], ordem)
            z = np.array([no["pontuacao"] for no in rede["nos"]])
            self.assertAlmostEqual(z.sum(), 1)
            self.assertTrue(np.all(z >= 0))
            # Referência direta do modelo original, incluindo a página sem saída.
            graus = np.asarray(matriz.sum(axis=1)).ravel()
            transicao = matriz.toarray() / np.maximum(graus, 1)[:, None]
            transicao[graus == 0] = 1 / 5
            referencia = np.linalg.solve(np.eye(5) - 0.85 * transicao.T, np.full(5, 0.03))
            np.testing.assert_allclose(z, referencia, rtol=0, atol=1e-9)

    def test_rede_grande(self):
        rede = dados.preparar_rede(
            dados.PASTA_DADOS / "exemplo-200-paginas-1000-links.npz", "Rede grande")
        self.assertEqual(rede["paginas"], 200)
        self.assertEqual(rede["links"], 1_000)
        self.assertEqual(len(rede["nos"]), 200)
        primeiras = sorted(rede["nos"], key=lambda no: -no["pontuacao"])[:10]
        self.assertEqual({no["id"] for no in primeiras}, {str(i) for i in range(10)})
        self.assertEqual({no["nome"] for no in primeiras}, set(dados.NOMES_DESTAQUES))
        self.assertGreater(min(no["recebidos"] for no in primeiras), 40)
        self.assertLess(max(no["recebidos"] for no in rede["nos"] if not no["destaque"]), 20)
        self.assertIn("fictícia", rede["descricao"])
        self.assertEqual(len(rede["arestas"]), 1_000)
        indices = {no["id"] for no in rede["nos"]}
        self.assertTrue(all(origem in indices and destino in indices
                            for origem, destino in rede["arestas"]))
        matriz = load_npz(dados.PASTA_DADOS / "exemplo-200-paginas-1000-links.npz")
        self.assertEqual(set(map(tuple, rede["arestas"])),
                         {(str(i), str(j)) for i, j in zip(*matriz.nonzero())})
        for no in rede["nos"]:
            self.assertEqual(sum(destino == no["id"] for _, destino in rede["arestas"]), no["recebidos"])
            self.assertEqual(sum(origem == no["id"] for origem, _ in rede["arestas"]), no["saidas"])



if __name__ == "__main__":
    unittest.main()
