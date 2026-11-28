// Sigma posiciona os nós; SVG permite duas retas paralelas com pontas de tamanho fixo.
export function desenharArestas(renderer, graph, obterSelecionado) {
  const svgNS = "http://www.w3.org/2000/svg";
  const criar = tag => document.createElementNS(svgNS, tag);
  const svg = criar("svg");
  svg.classList.add("arestas");
  svg.setAttribute("aria-hidden", "true");
  const defs = criar("defs");
  const cores = { normal: "#71829b", saida: "#315fbd", entrada: "#a4510b", apagada: "#d9e0eb" };
  const muitosNos = graph.order > 20;
  for (const [nome, cor] of Object.entries(cores)) {
    const marker = criar("marker");
    for (const [chave, valor] of Object.entries({ id: `seta-${nome}`, viewBox: "0 0 16 14",
      refX: 16, refY: 7, markerWidth: muitosNos ? 7 : 16, markerHeight: muitosNos ? 6 : 14, markerUnits: "userSpaceOnUse", orient: "auto" })) {
      marker.setAttribute(chave, valor);
    }
    const ponta = criar("path");
    ponta.setAttribute("d", "M 0 0 L 16 7 L 0 14 Z");
    ponta.setAttribute("fill", cor);
    marker.append(ponta);
    defs.append(marker);
  }
  svg.append(defs);
  const linhas = graph.mapEdges((id, atributos, origem, destino) => {
    const linha = criar("line");
    linha.dataset.origem = origem;
    linha.dataset.destino = destino;
    svg.append(linha);
    return { origem, destino, linha };
  });
  renderer.getCanvases().nodes.before(svg);

  function atualizar() {
    const selecionado = obterSelecionado();
    for (const { origem, destino, linha } of linhas) {
      const a = renderer.graphToViewport(graph.getNodeAttributes(origem));
      const b = renderer.graphToViewport(graph.getNodeAttributes(destino));
      const raioA = renderer.scaleSize(renderer.getNodeDisplayData(origem).size);
      const raioB = renderer.scaleSize(renderer.getNodeDisplayData(destino).size);
      const distancia = Math.max(Math.hypot(b.x - a.x, b.y - a.y), 1e-6);
      const dx = (b.x - a.x) / distancia, dy = (b.y - a.y) / distancia;
      // Cada sentido usa seu lado direito, separando os links recíprocos.
      const deslocamento = graph.hasEdge(destino, origem) ? Math.min(8, raioA / 2, raioB / 2) : 0;
      const inicio = Math.min(Math.sqrt(raioA ** 2 - deslocamento ** 2) + 2, distancia / 3);
      const fim = Math.min(Math.sqrt(raioB ** 2 - deslocamento ** 2) + 2, distancia / 3);
      const coordenadas = { x1: a.x + dx * inicio - dy * deslocamento,
        y1: a.y + dy * inicio + dx * deslocamento,
        x2: b.x - dx * fim - dy * deslocamento,
        y2: b.y - dy * fim + dx * deslocamento };
      for (const [chave, valor] of Object.entries(coordenadas)) linha.setAttribute(chave, valor);
      const cor = selecionado === null ? "normal" : origem === selecionado ? "saida"
        : destino === selecionado ? "entrada" : "apagada";
      linha.setAttribute("stroke", cores[cor]);
      linha.setAttribute("stroke-width", cor === "apagada" ? 1 : 2);
      linha.setAttribute("opacity", muitosNos && (cor === "normal" || cor === "apagada") ? 0.25 : 1);
      linha.setAttribute("marker-end", `url(#seta-${cor})`);
    }
  }
  renderer.on("afterRender", atualizar);
  atualizar();
}
