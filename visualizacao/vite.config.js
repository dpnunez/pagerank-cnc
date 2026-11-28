import { defineConfig } from "vite";
import { execFile } from "node:child_process";
import { existsSync } from "node:fs";
import { fileURLToPath } from "node:url";

const ambienteLocal = fileURLToPath(new URL("../../.venv/bin/python", import.meta.url));
const python = process.env.PAGERANK_PYTHON || (existsSync(ambienteLocal) ? ambienteLocal : "python3");
const script = fileURLToPath(new URL("./dados.py", import.meta.url));

function registrarApi(server) {
  server.middlewares.use("/api/redes", (req, res) => {
    if (req.method !== "GET") {
      res.writeHead(405, { Allow: "GET" }).end();
      return;
    }
    execFile(python, [script], { timeout: 30_000, maxBuffer: 1024 * 1024 }, (erro, saida, stderr) => {
      res.setHeader("Content-Type", "application/json; charset=utf-8");
      res.setHeader("Cache-Control", "no-store");
      if (erro) {
        console.error(stderr || erro.message);
        res.statusCode = 500;
        res.end(JSON.stringify({ erro: "Não foi possível calcular a rede. Confira o Python, os arquivos NPZ e o terminal." }));
      } else {
        res.end(saida);
      }
    });
  });
}

export default defineConfig({
  plugins: [{ name: "pagerank-python", configureServer: registrarApi, configurePreviewServer: registrarApi }],
});
