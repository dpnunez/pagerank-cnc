import { DirectedGraph } from "graphology";
import Sigma from "sigma";
import { drawDiscNodeLabel } from "sigma/rendering";
import "./style.css";
import { desenharArestas } from "./arestas.js";

const cenario = document.querySelector("#cenario");
const escala = document.querySelector("#escala");
const ranking = document.querySelector("#ranking");
const detalhe = document.querySelector("#detalhe");
const centralizar = document.querySelector("#centralizar");
const percentual = new Intl.NumberFormat("pt-BR", { style: "percent", minimumFractionDigits: 4 });
let graph, renderer, selecionado = null, vizinhos = new Set();

function elemento(tag, texto, classe) {
  const item = document.createElement(tag);
  item.textContent = texto;
  if (classe) item.className = classe;
  return item;
}

function selecionar(id) {
  selecionado = id;
  vizinhos = new Set(id === null ? [] : graph.neighbors(id));
  for (const botao of ranking.querySelectorAll("button")) {
    botao.setAttribute("aria-pressed", String(botao.dataset.id === id));
  }
  if (id === null) {
    detalhe.replaceChildren(elemento("h2", "Explore as conexões"),
      elemento("p", "Selecione uma página no grafo ou no ranking.", "muted"));
  } else {
    const no = graph.getNodeAttributes(id);
    detalhe.replaceChildren(
      elemento("h2", no.nome),
      elemento("p", percentual.format(no.pontuacao), "pontuacao"),
      elemento("p", `Índice ${id} no arquivo NPZ`, "muted"),
      elemento("p", `${no.recebidos} links recebidos · ${no.saidas} links de saída`),
      elemento("p", "Laranja: links que chegam", "entrada"),
      elemento("p", "Azul: links que saem", "saida"),
    );
  }
  renderer.refresh();
}

function mostrar(rede) {
  if (renderer) renderer.kill();
  document.querySelector("#grafo .arestas")?.remove();
  selecionado = null;
  vizinhos.clear();
  graph = new DirectedGraph();
  const maior = Math.max(...rede.nos.map(no => no.pontuacao));
  const muitosNos = rede.nos.length > 20;
  const destaques = rede.nos.filter(no => no.destaque);
  rede.nos.forEach((no, i) => {
    const angulo = no.destaque ? Math.PI / 2 + 2 * Math.PI * destaques.indexOf(no) / destaques.length
      : muitosNos ? i * Math.PI * (3 - Math.sqrt(5))
      : Math.PI / 2 + 2 * Math.PI * i / rede.nos.length;
    const raio = no.destaque ? 0.35 : muitosNos ? 0.65 + 0.4 * Math.sqrt((i + 0.5) / rede.nos.length) : 1;
    graph.addNode(no.id, { ...no, label: no.nome, x: raio * Math.cos(angulo), y: raio * Math.sin(angulo),
      size: muitosNos ? 3 + 17 * Math.sqrt(no.pontuacao / maior)
        : 9 + 21 * Math.sqrt(no.pontuacao / maior), color: no.destaque ? "#32804a" : "#416fc9" });
  });
  rede.arestas.forEach(([origem, destino]) => graph.addEdge(origem, destino, { size: 2.5, color: "#71829b" }));
  renderer = new Sigma(graph, document.querySelector("#grafo"), {
    defaultDrawNodeHover: drawDiscNodeLabel,
    defaultEdgeType: "arrow", labelColor: { color: "#202b3d" }, labelSize: 13,
    labelFont: "system-ui", labelDensity: 1, labelRenderedSizeThreshold: 0, stagePadding: 85,
    nodeReducer(id, atributos) {
      if (selecionado === null) return atributos;
      const ativo = id === selecionado || vizinhos.has(id);
      return { ...atributos, color: id === selecionado ? "#32804a"
        : ativo ? "#416fc9" : "#dce2ec", label: ativo ? atributos.label : "",
        highlighted: id === selecionado };
    },
    edgeReducer() { return { hidden: true }; },
  });
  desenharArestas(renderer, graph, () => selecionado);
  // Fixar os limites evita que arrastar um nó reescale o grafo inteiro.
  renderer.setCustomBBox(renderer.getBBox());
  let arrastado = null;
  renderer.on("downNode", ({ node }) => { arrastado = node; });
  renderer.getMouseCaptor().on("mousemovebody", evento => {
    if (arrastado === null) return;
    const posicao = renderer.viewportToGraph(evento);
    graph.mergeNodeAttributes(arrastado, posicao);
    evento.preventSigmaDefault();
    evento.original.preventDefault();
    evento.original.stopPropagation();
  });
  renderer.getMouseCaptor().on("mouseup", () => { arrastado = null; });
  renderer.on("clickNode", ({ node }) => selecionar(node));
  renderer.on("clickStage", () => selecionar(null));

  ranking.replaceChildren();
  [...rede.nos].sort((a, b) => b.pontuacao - a.pontuacao).forEach((no, i) => {
    const botao = elemento("button", "");
    botao.dataset.id = no.id;
    botao.append(elemento("span", String(i + 1).padStart(2, "0"), "posicao"),
      elemento("span", no.nome), elemento("strong", percentual.format(no.pontuacao)));
    botao.addEventListener("click", () => selecionar(no.id));
    const linha = document.createElement("li");
    linha.append(botao);
    ranking.append(linha);
  });
  escala.textContent = `${rede.paginas} páginas · ${rede.links} links · Rede completa.`;
  if (rede.descricao) escala.textContent += ` ${rede.descricao}`;
  document.querySelector("#metodo").textContent =
    `${rede.metodo} · α = ${rede.alpha.toLocaleString("pt-BR")} · ${rede.iteracoes} varreduras · Resíduo ${rede.residuo.toExponential(2)}`;
  centralizar.disabled = false;
  selecionar(null);
}

centralizar.addEventListener("click", () => renderer.getCamera().animatedReset());

async function iniciar() {
  const resposta = await fetch("/api/redes");
  const dados = await resposta.json();
  if (!resposta.ok) throw new Error(dados.erro);
  dados.forEach((rede, i) => cenario.add(new Option(rede.titulo, i)));
  cenario.addEventListener("change", () => mostrar(dados[Number(cenario.value)]));
  mostrar(dados[0]);
  cenario.disabled = false;
}
iniciar().catch(erro => { escala.textContent = erro.message; });
if (import.meta.hot) import.meta.hot.dispose(() => {
  renderer?.kill();
  document.querySelector("#grafo .arestas")?.remove();
});
