/* homeostatica · render de Mermaid para SVG vetorial
 * Usa o Chrome já instalado e o bundle do próprio pacote mermaid.
 * Cache por hash em out/.mermaid, para não repintar o mesmo diagrama.
 */
import fs from "node:fs/promises";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer-core";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const BUNDLE = path.resolve(__dirname, "../node_modules/mermaid/dist/mermaid.min.js");

/* Paleta de design-tokens.css aplicada ao tema base do Mermaid */
const VARIAVEIS = {
  primaryColor: "#F6F1E7",
  primaryTextColor: "#121C4F",
  primaryBorderColor: "#2C3B8E",
  secondaryColor: "#E9DFC8",
  secondaryTextColor: "#392E22",
  secondaryBorderColor: "#DCCFB6",
  tertiaryColor: "#FAF7F2",
  tertiaryTextColor: "#392E22",
  tertiaryBorderColor: "#EDC967",
  lineColor: "#2C3B8E",
  textColor: "#392E22",
  fontFamily: "Public Sans, Arial, sans-serif",
  fontSize: "13px",
  nodeBorder: "#2C3B8E",
  clusterBkg: "#FAF7F2",
  clusterBorder: "#DCCFB6",
  edgeLabelBackground: "#FAF7F2",
  titleColor: "#121C4F",
};

let sessao = null;

/* Layout compacto: em A5, espaçamento folgado encolhe o texto do diagrama */
const LAYOUT = {
  flowchart: {
    curve: "basis",
    htmlLabels: false,
    useMaxWidth: true,
    nodeSpacing: 26,
    rankSpacing: 38,
    padding: 8,
  },
  sequence: { useMaxWidth: true, actorMargin: 26 },
  timeline: { useMaxWidth: true },
  mindmap: { useMaxWidth: true },
};

async function abrir() {
  if (sessao) return sessao;
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: true,
    args: ["--no-sandbox", "--font-render-hinting=none", "--allow-file-access-from-files"],
  });
  const page = await browser.newPage();
  await page.setContent("<!doctype html><html><body></body></html>");
  const js = await fs.readFile(BUNDLE, "utf8");
  await page.addScriptTag({ content: js });
  await page.evaluate((vars, layout) => {
    window.mermaid.initialize({
      startOnLoad: false,
      theme: "base",
      securityLevel: "loose",
      fontFamily: vars.fontFamily,
      themeVariables: vars,
      ...layout,
    });
  }, VARIAVEIS, LAYOUT);
  sessao = { browser, page };
  return sessao;
}

/* O SVG sai sem largura fixa, para obedecer a coluna do PDF */
function normalizar(svg) {
  return svg.replace(/<svg([^>]*)>/, (m, attrs) => {
    const limpo = attrs
      .replace(/\sstyle="[^"]*"/, "")
      .replace(/\swidth="[^"]*"/, "")
      .replace(/\sheight="[^"]*"/, "");
    return `<svg${limpo}>`;
  });
}

export async function renderizar(codigo, { cacheDir } = {}) {
  const hash = crypto
    .createHash("sha1")
    .update(codigo + JSON.stringify(VARIAVEIS) + JSON.stringify(LAYOUT))
    .digest("hex")
    .slice(0, 16);

  const cache = cacheDir ? path.join(cacheDir, `${hash}.svg`) : null;
  if (cache) {
    try {
      return await fs.readFile(cache, "utf8");
    } catch {
      /* sem cache, segue para renderizar */
    }
  }

  const { page } = await abrir();
  let svg;
  try {
    svg = await page.evaluate(
      async (code, id) => {
        const { svg } = await window.mermaid.render(id, code);
        return svg;
      },
      codigo,
      `d${hash.slice(0, 8)}`,
    );
  } catch (erro) {
    throw new Error(`Mermaid falhou: ${erro.message}`);
  }

  const limpo = normalizar(svg);
  if (cache) {
    await fs.mkdir(cacheDir, { recursive: true });
    await fs.writeFile(cache, limpo, "utf8");
  }
  return limpo;
}

export async function fechar() {
  if (!sessao) return;
  await sessao.browser.close();
  sessao = null;
}
