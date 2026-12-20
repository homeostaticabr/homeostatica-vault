#!/usr/bin/env node
/* homeostatica · motor editorial
 * Markdown -> HTML paged -> PDF (A5/A4) via Chrome + Paged.js
 *
 * Uso: node build.mjs pdf "caminho/arquivo.md" [--saida nome]
 */
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { spawn } from "node:child_process";
import matter from "gray-matter";
import MarkdownIt from "markdown-it";
import container from "markdown-it-container";
import puppeteer from "puppeteer-core";
import { renderizar as renderizarMermaid, fechar as fecharMermaid } from "./lib/mermaid.mjs";
import { gerarDeckPptx } from "./lib/deck-pptx.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ATIVOS = path.resolve(__dirname, "..");
const FONTES = path.join(ATIVOS, "fontes");
const LOGOS = path.join(ATIVOS, "logos");
const OUT = path.join(__dirname, "out");

const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const POLYFILL = path.join(__dirname, "node_modules/pagedjs/dist/paged.polyfill.js");

/* ---------------------------------------------------------------- helpers */

const slug = (s) =>
  s.normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");

const fileUrl = (p) => "file://" + p.split("/").map(encodeURIComponent).join("/");

const readSvg = (name) => fs.readFile(path.join(LOGOS, name), "utf8");

const escapeHtml = (s) =>
  s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

/* ------------------------------------------------------------ markdown-it */

function criarMarkdown({ quebraSecao = false } = {}) {
  const md = new MarkdownIt({
    html: true,
    linkify: true,
    typographer: true,
    langPrefix: "language-",
  });

  // Pilha dos containers abertos no render atual. Serve para saber se a imagem
  // está dentro de um bloco que esconde a legenda.
  const pilhaBlocos = [];

  // Figuras: toda imagem vira <figure> com legenda do alt
  const renderImage = md.renderer.rules.image;
  md.renderer.rules.image = (tokens, idx, options, env, self) => {
    const t = tokens[idx];
    t.attrSet("loading", "eager");
    const alt = t.content || "";
    const img = renderImage
      ? renderImage(tokens, idx, options, env, self)
      : `<img src="${t.attrGet("src")}" alt="${escapeHtml(alt)}">`;
    if (!alt) return img;
    // No `figura fundo` a legenda fica coberta pelo véu. Marcá-la evita que ela
    // consuma um número e deixe buraco na sequência visível.
    const atributo = pilhaBlocos.at(-1) === "fundo" ? " data-legenda-oculta" : "";
    return `<figure>${img}<figcaption${atributo}>${escapeHtml(alt)}</figcaption></figure>`;
  };

  // Headings com id estável + registro para o sumário
  md.renderer.rules.heading_open = (tokens, idx, options, env, self) => {
    const inline = tokens[idx + 1];
    const texto = (inline?.children || [])
      .filter((c) => c.type === "text" || c.type === "code_inline")
      .map((c) => c.content)
      .join(" ")
      .replace(/\s+/g, " ")
      .trim();
    const id = slug(texto) || `secao-${idx}`;
    tokens[idx].attrSet("id", id);
    const nivel = Number(tokens[idx].tag.slice(1));
    if (env?.headings) env.headings.push({ nivel, texto, id });
    return self.renderToken(tokens, idx, options);
  };

  const bloco = (nome, classe, tag = "div") =>
    md.use(container, nome, {
      render: (tokens, idx) => {
        if (tokens[idx].nesting !== 1) {
          pilhaBlocos.pop();
          return `</${tag}>`;
        }
        // Variante opcional: `::: figura larga` gera a classe `figura-larga`
        const variante = tokens[idx].info.trim().split(/\s+/).slice(1).join("-");
        pilhaBlocos.push(variante);
        const classes = variante ? `${classe} ${classe}-${variante}` : classe;
        return `<${tag} class="${classes}">`;
      },
    });

  bloco("destaque", "destaque");
  bloco("pagina", "pagina");
  bloco("compacta", "compacta");
  bloco("figura", "figura");
  bloco("checklist", "checklist");
  bloco("abertura", "abertura");

  // Nota lateral: aceita título curto na linha de abertura
  md.use(container, "nota", {
    render: (tokens, idx) => {
      if (tokens[idx].nesting !== 1) return "</aside>";
      const titulo = tokens[idx].info.trim().slice("nota".length).trim();
      return `<aside class="nota">${
        titulo ? `<div class="nota-titulo">${escapeHtml(titulo)}</div>` : ""
      }`;
    },
  });

  agruparTitulosComProximo(md, quebraSecao);

  return md;
}

/* Mantém título e primeiro bloco juntos, para não sobrar título no pé da página.
 * Página com título seguido de parágrafo é o caso crítico. Lista longa não entra
 * no grupo, porque mover a lista inteira abriria um vão grande na página. */
function agruparTitulosComProximo(md, quebraSecao = false) {
  md.core.ruler.push("keep_with_next", (state) => {
    const s = state.tokens;
    const saida = [];
    const html = (conteudo) => {
      const t = new state.Token("html_block", "", 0);
      t.content = conteudo;
      return t;
    };
    // O Paged.js resolve quebras por seletor dentro do conteúdo, então a classe
    // da quebra precisa estar no próprio elemento, nunca em `body`.
    const marcaQuebra = (tk) => {
      if (quebraSecao && tk.tag === "h2") tk.attrJoin("class", "quebra-antes");
    };
    const classeGrupo = quebraSecao ? "keep quebra-antes" : "keep";
    // A abertura de capítulo cuida do próprio ritmo: nada de agrupar nem
    // duplicar a quebra de página dentro dela.
    let dentroAbertura = 0;

    for (let i = 0; i < s.length; i++) {
      const tk = s[i];
      if (tk.type === "container_abertura_open") {
        dentroAbertura += 1;
        saida.push(tk);
        continue;
      }
      if (tk.type === "container_abertura_close") {
        dentroAbertura -= 1;
        saida.push(tk);
        continue;
      }
      if (dentroAbertura > 0) {
        saida.push(tk);
        continue;
      }
      const ehTitulo = tk.type === "heading_open" && (tk.tag === "h2" || tk.tag === "h3");
      if (!ehTitulo) {
        saida.push(tk);
        continue;
      }

      let fimTitulo = i;
      while (fimTitulo < s.length && s[fimTitulo].type !== "heading_close") fimTitulo++;

      const proximo = s[fimTitulo + 1];
      if (!proximo || proximo.nesting !== 1) {
        saida.push(tk);
        continue;
      }

      let profundidade = 0;
      let fimBloco = fimTitulo + 1;
      for (let k = fimTitulo + 1; k < s.length; k++) {
        if (s[k].nesting === 1) profundidade++;
        else if (s[k].nesting === -1) {
          profundidade--;
          if (profundidade === 0) { fimBloco = k; break; }
        }
      }

      // Título seguido de outro título: cada um cuida do próprio par
      if (proximo.type === "heading_open") {
        marcaQuebra(tk);
        saida.push(...s.slice(i, fimTitulo + 1));
        i = fimTitulo;
        continue;
      }

      // Tabela grande já tem regra própria e pode exceder a página: fica fora
      if (proximo.type === "table_open") {
        marcaQuebra(tk);
        saida.push(...s.slice(i, fimTitulo + 1));
        i = fimTitulo;
        continue;
      }

      // Lista com mais de 3 itens fica fora do grupo
      const ehLista = proximo.type === "bullet_list_open" || proximo.type === "ordered_list_open";
      if (ehLista) {
        const itens = s.slice(fimTitulo + 1, fimBloco + 1)
          .filter((t) => t.type === "list_item_open").length;
        if (itens > 3) {
          marcaQuebra(tk);
          saida.push(...s.slice(i, fimTitulo + 1));
          i = fimTitulo;
          continue;
        }
      }

      saida.push(html(`<div class="${classeGrupo}">`));
      saida.push(...s.slice(i, fimBloco + 1));
      saida.push(html("</div>"));
      i = fimBloco;
    }

    s.length = 0;
    s.push(...saida);
  });
}

/* Blocos de colunas: ::: cols-2 ... +++ ... ::: */
function extrairColunas(fonte, md) {
  const blocos = [];
  const regex = /^::: cols-([23])[ \t]*\n([\s\S]*?)^:::[ \t]*$/gm;
  const processado = fonte.replace(regex, (_m, n, corpo) => {
    const partes = corpo.split(/^\+\+\+[ \t]*$/m);
    const colunas = partes
      .map((p) => md.render(p, { headings: [] }))
      .map((html) => `<div class="col">${html}</div>`)
      .join("");
    const alvo = `<div class="cols-${n}">${colunas}</div>`;
    const marca = `COLUNASBLOCK${blocos.length}`;
    blocos.push(alvo);
    return `\n\n${marca}\n\n`;
  });
  return { processado, blocos };
}

/* Componentes de partes: `+++` separa os campos fixos de cada bloco.
 * O render é feito antes da montagem para o container não virar parágrafo. */
function extrairPartes(fonte, md) {
  const blocos = [];
  const nomes = ["numero", "citacao", "comparacao", "definicao", "passos"];
  const regex = new RegExp(`^::: (${nomes.join("|")})[ \\t]*\\n([\\s\\S]*?)^:::[ \\t]*$`, "gm");

  const corpo = (s) => md.render(String(s || "").trim(), { headings: [] });
  const linha = (s) => md.renderInline(String(s || "").trim());

  const montar = {
    numero: ([valor, rotulo, fonte]) => `
      <div class="numero">
        ${valor ? `<div class="numero-valor">${escapeHtml(valor)}</div>` : ""}
        ${rotulo ? `<div class="numero-rotulo">${corpo(rotulo)}</div>` : ""}
        ${fonte ? `<div class="numero-fonte">${corpo(fonte)}</div>` : ""}
      </div>`,
    citacao: ([texto, autor]) => `
      <blockquote class="citacao">
        <div class="citacao-texto">${corpo(texto)}</div>
        ${autor ? `<div class="citacao-autor">${linha(autor)}</div>` : ""}
      </blockquote>`,
    comparacao: ([rotuloA, textoA, rotuloB, textoB]) => `
      <div class="comparacao">
        <div class="comparacao-coluna">
          ${rotuloA ? `<div class="comparacao-rotulo">${escapeHtml(rotuloA)}</div>` : ""}
          <div class="comparacao-texto">${corpo(textoA)}</div>
        </div>
        <div class="comparacao-coluna">
          ${rotuloB ? `<div class="comparacao-rotulo">${escapeHtml(rotuloB)}</div>` : ""}
          <div class="comparacao-texto">${corpo(textoB)}</div>
        </div>
      </div>`,
    definicao: ([termo, texto]) => `
      <div class="definicao">
        <div class="definicao-termo">${escapeHtml(termo)}</div>
        <div class="definicao-texto">${corpo(texto)}</div>
      </div>`,
    passos: (partes) => `
      <ol class="passos">
        ${partes.filter(Boolean).map((p, i) => `<li><span class="passo-numero">${String(i + 1).padStart(2, "0")}</span><div class="passo-texto">${corpo(p)}</div></li>`).join("")}
      </ol>`,
  };

  const processado = fonte.replace(regex, (_m, nome, conteudo) => {
    const partes = String(conteudo).split(/^\+\+\+[ \t]*$/m).map((p) => p.trim());
    const marca = `PARTESBLOCK${blocos.length}`;
    blocos.push(montar[nome](partes));
    return `\n\n${marca}\n\n`;
  });

  return { processado, blocos };
}

/* Diagramas: `::: mermaid Legenda` ... `:::` viram SVG vetorial no build.
 * O Paged.js não paginaria um Mermaid vivo, então o desenho é resolvido antes. */
async function extrairMermaid(fonte) {
  const blocos = [];
  const regex = /^::: mermaid[ \t]*(.*)\n([\s\S]*?)^:::[ \t]*$/gm;

  const processado = fonte.replace(regex, (_m, legenda, codigo) => {
    const texto = String(legenda || "").trim();
    const corpo = String(codigo || "").trim();
    const marca = `DIAGRAMABLOCK${blocos.length}`;
    blocos.push({ texto, corpo, marca });
    return `\n\n${marca}\n\n`;
  });

  for (const bloco of blocos) {
    let conteudo;
    try {
      const svg = await renderizarMermaid(bloco.corpo, {
        cacheDir: path.join(OUT, ".mermaid"),
      });
      conteudo = `<figure class="diagrama">${svg}${
        bloco.texto ? `<figcaption>${escapeHtml(bloco.texto)}</figcaption>` : ""
      }</figure>`;
    } catch (erro) {
      console.warn(`! Mermaid não renderizou: ${erro.message}`);
      conteudo = `<figure class="diagrama diagrama-falhou"><pre><code>${escapeHtml(
        bloco.corpo,
      )}</code></pre>${bloco.texto ? `<figcaption>${escapeHtml(bloco.texto)}</figcaption>` : ""}</figure>`;
    }
    bloco.html = conteudo;
  }

  return { processado, blocos };
}

/* ---------------------------------------------------------------- render */

async function montarHtml(arquivo, opts = {}) {
  const bruto = await fs.readFile(arquivo, "utf8");
  const { data, content } = matter(bruto);

  const h1 = content.match(/^#[ \t]+(.+)$/m);
  const titulo = data.titulo || (h1 ? h1[1].trim() : path.basename(arquivo, ".md"));

  // Remove o H1 inicial: ele vira capa
  let corpo = content.replace(/^#[ \t]+.+\n?/m, "").trim();

  const md = criarMarkdown({ quebraSecao: data.quebra_secao === true });
  const { processado: semDiagramas, blocos: diagramas } = await extrairMermaid(corpo);
  const { processado, blocos } = extrairColunas(semDiagramas, md);
  const { processado: semPartes, blocos: partes } = extrairPartes(processado, md);
  const env = { headings: [] };
  let html = md.render(semPartes, env);
  html = html.replace(/<p>\s*(COLUNASBLOCK\d+)\s*<\/p>|COLUNASBLOCK\d+/g,
    (m) => blocos[Number(m.replace(/\D/g, ""))] || m);
  html = html.replace(/<p>\s*PARTESBLOCK\d+\s*<\/p>|PARTESBLOCK\d+/g,
    (m) => partes[Number(m.replace(/\D/g, ""))] || m);

  // Sumário
  const profundidade = Number(data.sumario_profundidade ?? 2);
  const entradas = env.headings.filter((h) => h.nivel === 2 || (h.nivel === 3 && profundidade >= 2));
  const toc = entradas
    .map((h) => {
      const m = h.texto.match(/^([\d.]+)\s*(.*)$/);
      const numero = m ? m[1].replace(/\.$/, "") : "";
      const texto = m ? m[2] : h.texto;
      const sub = h.nivel === 3 ? " class=\"toc-sub-item\"" : "";
      return `<li${sub}><a class="toc-entrada" href="#${h.id}">
        <span class="toc-numero">${escapeHtml(numero)}</span>
        <span class="toc-texto">${escapeHtml(texto)}</span>
        <span class="toc-pagina"></span>
      </a></li>`;
    })
    .join("\n");

  const sumarioAtivo = data.sumario !== false && entradas.length > 0;

  const colecao = data.colecao || "Coleção Emoção Única";
  const publico = /PublicoGeral|publico-geral/i.test(arquivo) ? "Público geral" : (data.publico || "");
  const subtitulo = data.subtitulo || ["Guia educativo", publico].filter(Boolean).join(" · ");

  const simbolo = (await readSvg("logo-mono-light.svg")).replace(/<svg([^>]*)>/, '<svg$1 aria-hidden="true">');

  // Caminhos de imagem relativos ao .md viram file:// absolutos
  const dirMd = path.dirname(path.resolve(arquivo));
  html = html.replace(/(<img[^>]+src=")([^"]+)(")/g, (m, a, src, b) => {
    if (/^(https?:|data:|file:)/.test(src)) return m;
    return a + fileUrl(path.resolve(dirMd, decodeURI(src))) + b;
  });

  // <figure> não pode viver dentro de <p>: extrai a figura e devolve o texto restante
  html = html.replace(/<p>([\s\S]*?)<\/p>/g, (inteiro, dentro) => {
    if (!dentro.includes("<figure")) return inteiro;
    return dentro
      .split(/(<figure[\s\S]*?<\/figure>)/g)
      .map((parte) => {
        if (!parte) return "";
        if (parte.startsWith("<figure")) return parte;
        return parte.trim() ? `<p>${parte}</p>` : "";
      })
      .join("");
  });

  // Numeração de figuras no build: o contador CSS não sobrevive à paginação.
  // Legendas marcadas como ocultas (figura fundo) ficam fora da sequência.
  let nFigura = 0;
  html = html.replace(/<figcaption>/g, () => `<figcaption data-figura="${++nFigura}">`);

  // Diagramas já desenhados em SVG entram no lugar das marcas
  html = html.replace(
    /<p>\s*DIAGRAMABLOCK(\d+)\s*<\/p>|DIAGRAMABLOCK(\d+)/g,
    (m, dentro, solto) => diagramas[Number(dentro ?? solto)]?.html || m,
  );

  const tokens = await fs.readFile(path.join(ATIVOS, "design-tokens.css"), "utf8");
  let css = await fs.readFile(path.join(__dirname, "styles/pdf.css"), "utf8");

  // Cabeçalho e rodapé vêm do frontmatter, com fallback seguro para cumprir qa.mjs
  const escCss = (s) => String(s ?? "").replace(/\\/g, "\\\\").replace(/"/g, '\\"');
  const rodapeFinal = data.rodape || "Material educativo · homeostatica";
  css = css
    .replace(/__FONT_DIR__/g, fileUrl(FONTES))
    .replace(/__TITULO__/g, escCss(data.cabecalho_esq ?? titulo))
    .replace(/__COLECAO__/g, escCss(data.cabecalho_dir ?? colecao))
    .replace(/__RODAPE__/g, escCss(rodapeFinal));

  const tamanho = data.formato === "A4" ? "A4" : "A5";
  if (tamanho === "A4") {
    // Margens A4 oficiais (18mm vertical, 16mm horizontal) conforme 02.03_DesignSystem.md
    css = css.replace("size: 148mm 210mm;", "size: 210mm 297mm;")
             .replace("margin: 20mm 16mm 18mm;", "margin: 18mm 16mm;")
             .replace("width: 148mm;\n  height: 210mm;", "width: 210mm;\n  height: 297mm;");
  }

  const sumarioHtml = sumarioAtivo
    ? `<section class="sumario">
         <div class="sumario-selo">${escapeHtml(titulo)}</div>
         <h1 class="sumario-titulo">Sumário</h1>
         <ul class="toc">${toc}</ul>
       </section>`
    : "";

  const ano = String(data.data || data.revisado || "").match(/\d{4}/)?.[0] || String(new Date().getFullYear());
  const classesCorpo = [];
  if (data.numerar_figuras !== false) classesCorpo.push("numerar-figuras");
  const classeCorpo = classesCorpo.length ? ` class="${classesCorpo.join(" ")}"` : "";

  let capaClasse = "";
  let capaFundo = "";
  if (data.capa_imagem) {
    const src = /^(https?:|data:|file:)/.test(data.capa_imagem)
      ? data.capa_imagem
      : fileUrl(path.resolve(dirMd, data.capa_imagem));
    capaClasse = ` capa-${data.capa_layout || "cheia"}`;
    capaFundo = `<div class="capa-fundo" style="background-image:url('${src}')"></div><div class="capa-veu"></div>`;
  }

  return `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>${escapeHtml(titulo)}</title>
<style>${tokens}</style>
<style>${css}</style>
<script>window.PagedConfig = { auto: false };</script>
<script src="${fileUrl(POLYFILL)}"></script>
<script>
  window.__paged = new Promise((resolve) => {
    document.addEventListener("DOMContentLoaded", () => {
      window.PagedPolyfill.preview()
        .then(() => document.fonts.ready)
        .then(() => { window.__pagedDone = true; resolve(); });
    });
  });
</script>
</head>
<body${classeCorpo}>

<section class="capa${capaClasse}">
  ${capaFundo}
  <div class="capa-conteudo">
    <div class="capa-simbolo">${simbolo}</div>
    <div class="capa-selo">${escapeHtml(colecao)}</div>
    <h1 class="capa-titulo">${escapeHtml(titulo)}</h1>
    <div class="capa-regua"></div>
    <p class="capa-subtitulo">${escapeHtml(subtitulo)}</p>
    <div class="capa-rodape">
      <div class="marca">homeostatica</div>
      <div class="meta">Edição ${escapeHtml(ano)}<br>material educativo</div>
    </div>
  </div>
</section>

${sumarioHtml}

<main class="conteudo">
${html}
</main>

</body>
</html>`;
}

/* ------------------------------------------------------------------ pdf */

async function gerarPdf(arquivo, { saida } = {}) {
  await fs.mkdir(OUT, { recursive: true });
  const nome = saida || slug(path.basename(arquivo, ".md"));
  const html = await montarHtml(arquivo);
  const htmlPath = path.join(OUT, `${nome}.html`);
  const origemPath = path.join(OUT, `.${nome}.fonte.html`);
  await fs.writeFile(origemPath, html, "utf8");

  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: true,
    args: ["--no-sandbox", "--font-render-hinting=none", "--allow-file-access-from-files"],
  });

  try {
    const page = await browser.newPage();
    await page.goto(fileUrl(origemPath), { waitUntil: "load", timeout: 60000 });

    await page.waitForFunction(() => window.__pagedDone === true, { timeout: 120000 });
    await page.evaluate(() => document.fonts.ready);

    await page.evaluate(() => {
      document.querySelectorAll("a.toc-entrada").forEach((a) => {
        const alvo = document.getElementById(a.getAttribute("href").slice(1));
        const pagina = alvo?.closest(".pagedjs_page");
        const slot = a.querySelector(".toc-pagina");
        if (slot && pagina) {
          slot.textContent = pagina.getAttribute("data-page-number") || "";
        }
      });
    });

    // HTML final sai depois da injeção, sem os scripts: prévia estática fiel,
    // sem repaginar quando aberta no navegador
    const estatico = (await page.content()).replace(/<script[\s\S]*?<\/script>/g, "");
    await fs.writeFile(htmlPath, estatico, "utf8");
    await fs.rm(origemPath, { force: true });

    // Diagnóstico de composição: título órfão no pé da página e imagem pequena
    const diagnostico = await page.evaluate(() => {
      const ultimoTexto = (raiz) => {
        const caminhante = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT);
        let ultimo = null;
        while (caminhante.nextNode()) {
          const no = caminhante.currentNode;
          if (no.textContent.trim().length > 1) ultimo = no;
        }
        return ultimo;
      };

      const orfaos = [];
      document.querySelectorAll(".pagedjs_page").forEach((pagina) => {
        const conteudo = pagina.querySelector(".pagedjs_page_content");
        if (!conteudo) return;
        const no = ultimoTexto(conteudo);
        const titulo = no?.parentElement?.closest("h2, h3");
        if (titulo) {
          orfaos.push(Number(pagina.getAttribute("data-page-number")) || 0);
        }
      });

      const imagens = [...document.querySelectorAll(".conteudo img")]
        .filter((img) => {
          const fonte = (img.getAttribute("src") || "").toLowerCase();
          if (fonte.includes(".svg")) return false;
          return img.naturalWidth > 0 && img.naturalWidth < 1000;
        })
        .map((img) => ({
          nome: decodeURI(img.getAttribute("src") || "").split("/").pop(),
          largura: img.naturalWidth,
        }));

      return { orfaos, imagens };
    });

    await page.addStyleTag({
      content: `
        @media print {
          html, body { background: #FAF7F2; }
          @page { margin: 0; }
          .pagedjs_pages { background: transparent; }
          .pagedjs_page { margin: 0 !important; box-shadow: none !important;
                          break-after: page; }
          .pagedjs_page:last-child { break-after: auto; }
        }`,
    });

    const pdfPath = path.join(OUT, `${nome}.pdf`);
    await page.pdf({
      path: pdfPath,
      preferCSSPageSize: true,
      printBackground: true,
      margin: { top: 0, right: 0, bottom: 0, left: 0 },
    });

    const paginas = await page.evaluate(() => document.querySelectorAll(".pagedjs_page").length);
    return { pdfPath, htmlPath, paginas, diagnostico };
  } finally {
    await browser.close();
  }
}

/* ------------------------------------------------------------------ deck */

const MARP = path.join(__dirname, "node_modules/.bin/marp");
const PANDOC = path.join(process.env.HOME, ".local/bin/pandoc");

async function gerarDeck(arquivo, { saida, imagem = false } = {}) {
  await fs.mkdir(OUT, { recursive: true });
  const nome = saida || slug(path.basename(arquivo, ".md"));

  const bruto = await fs.readFile(arquivo, "utf8");
  const { data, content } = matter(bruto);
  const cabecalho = [
    "---",
    "marp: true",
    `theme: ${data.theme || "homeostatica"}`,
    "paginate: true",
    "size: 16:9",
    "---",
    "",
  ].join("\n");

  const fonte = path.join(OUT, `${nome}.deck.md`);
  await fs.writeFile(fonte, cabecalho + content, "utf8");

  // Tema com tokens oficiais e caminho absoluto das fontes (independencia visual homeostatica)
  const tokens = await fs.readFile(path.join(ATIVOS, "design-tokens.css"), "utf8");
  const temaBruto = await fs.readFile(path.join(__dirname, "styles/deck.css"), "utf8");
  const tema = path.join(OUT, "homeostatica-theme.css");
  await fs.writeFile(
    tema,
    `${tokens}\n${temaBruto.replace(/__FONT_DIR__/g, fileUrl(FONTES))}`,
    "utf8",
  );

  const pdfPath = path.join(OUT, `${nome}.deck.pdf`);
  const htmlPath = path.join(OUT, `${nome}.deck.html`);

  const comum = ["--theme-set", tema, "--allow-local-files", "--no-stdin"];
  const rodar = (extra) =>
    new Promise((resolve, reject) => {
      const p = spawn(MARP, [...comum, ...extra], {
        env: { ...process.env, CHROME_PATH: CHROME },
        stdio: ["ignore", "ignore", "pipe"],
      });
      let erro = "";
      p.stderr.on("data", (d) => (erro += d));
      p.on("error", reject);
      p.on("close", (code) =>
        code === 0 ? resolve() : reject(new Error(erro.trim() || `marp saiu com ${code}`)),
      );
    });

  await rodar(["--pdf", "-o", pdfPath, fonte]);
  await rodar(["--html", "-o", htmlPath, fonte]);

  if (imagem) {
    const pptxPath = path.join(OUT, `${nome}.deck-imagem.pptx`);
    await rodar(["--pptx", "-o", pptxPath, fonte]);
    const slides = await contarSlides(pptxPath);
    return { pdfPath, pptxPath, htmlPath, slides, editavel: false };
  }

  const pptxPath = path.join(OUT, `${nome}.deck.pptx`);
  const { slides } = await gerarDeckPptx(htmlPath, pptxPath);
  return { pdfPath, pptxPath, htmlPath, slides, editavel: true };
}

/* ------------------------------------------------------------------ pptx */

async function gerarPptx(arquivo, { saida } = {}) {
  await fs.mkdir(OUT, { recursive: true });
  const nome = saida || slug(path.basename(arquivo, ".md"));
  const pptxPath = path.join(OUT, `${nome}.pptx`);
  const referencia = path.join(__dirname, "styles/referencia.pptx");

  const { data } = matter(await fs.readFile(arquivo, "utf8"));
  const nivel = String(data.slide_level || 2);

  await new Promise((resolve, reject) => {
    const p = spawn(
      PANDOC,
      [arquivo, "-f", "markdown", "-t", "pptx", `--slide-level=${nivel}`,
       `--reference-doc=${referencia}`, "-o", pptxPath],
      { stdio: ["ignore", "ignore", "pipe"] },
    );
    let erro = "";
    p.stderr.on("data", (d) => (erro += d));
    p.on("error", reject);
    p.on("close", (code) =>
      code === 0 ? resolve() : reject(new Error(erro.trim() || `pandoc saiu com ${code}`)),
    );
  });

  const slides = await contarSlides(pptxPath);
  return { pptxPath, slides };
}

async function contarSlides(arquivo) {
  const { execFile } = await import("node:child_process");
  return new Promise((resolve, reject) => {
    execFile("/usr/bin/unzip", ["-Z1", arquivo], (erro, saida) => {
      if (erro) return reject(erro);
      const n = saida.split("\n").filter((l) => /^ppt\/slides\/slide\d+\.xml$/.test(l)).length;
      resolve(n);
    });
  });
}

/* -------------------------------------------------------------- catálogo */

async function gerarCatalogo() {
  const template = path.join(__dirname, "templates/catalogo.md");
  const { pdfPath, htmlPath, paginas } = await gerarPdf(template, { saida: "catalogo" });

  const pasta = path.join(OUT, "catalogo");
  await fs.rm(pasta, { recursive: true, force: true });
  await fs.mkdir(pasta, { recursive: true });

  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: true,
    args: ["--no-sandbox", "--font-render-hinting=none", "--allow-file-access-from-files"],
  });
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 800, height: 1120, deviceScaleFactor: 2 });
    await page.goto(fileUrl(htmlPath), { waitUntil: "load", timeout: 60000 });
    await page.evaluate(() => document.fonts.ready);
    const folhas = await page.$$(".pagedjs_page");
    for (let i = 0; i < folhas.length; i++) {
      const nome = `pagina-${String(i + 1).padStart(2, "0")}.png`;
      await folhas[i].screenshot({ path: path.join(pasta, nome) });
    }
  } finally {
    await browser.close();
  }

  return { pdfPath, htmlPath, paginas, pasta };
}

/* ------------------------------------------------------------------ cli */

const [, , comando, entrada, ...resto] = process.argv;

if (!comando || comando === "--help") {
  console.log(`homeostatica editorial

  node build.mjs pdf  "caminho/arquivo.md" [--saida nome]
  node build.mjs deck "caminho/deck.md"   [--saida nome] [--imagem]
  node build.mjs pptx "caminho/arquivo.md" [--saida nome]
  node build.mjs catalogo                  # PDF e PNGs do catálogo
`);
  process.exit(0);
}

if (!["pdf", "deck", "pptx", "catalogo"].includes(comando)) {
  console.error(`Comando desconhecido: ${comando}. Use pdf, deck, pptx ou catalogo.`);
  process.exit(1);
}

if (comando === "catalogo") {
  try {
    const r = await gerarCatalogo();
    console.log(`PDF   ${r.pdfPath}`);
    console.log(`HTML  ${r.htmlPath}`);
    console.log(`PNGs  ${r.pasta} (${r.paginas})`);
  } finally {
    await fecharMermaid();
  }
  process.exit(0);
}

if (!entrada) {
  console.error("Informe o caminho do arquivo .md");
  process.exit(1);
}

const idxSaida = resto.indexOf("--saida");
const saida = idxSaida >= 0 ? resto[idxSaida + 1] : undefined;

if (comando === "deck") {
  const imagem = resto.includes("--imagem");
  const r = await gerarDeck(path.resolve(entrada), { saida, imagem });
  console.log(`PDF   ${r.pdfPath}`);
  console.log(`PPTX  ${r.pptxPath} (${r.editavel ? "editavel" : "imagem Marp"})`);
  console.log(`HTML  ${r.htmlPath}`);
  console.log(`Slides ${r.slides}`);
} else if (comando === "pptx") {
  const r = await gerarPptx(path.resolve(entrada), { saida });
  console.log(`PPTX  ${r.pptxPath}`);
  console.log(`Slides ${r.slides}`);
} else {
  try {
    const r = await gerarPdf(path.resolve(entrada), { saida });
    console.log(`PDF   ${r.pdfPath}`);
    console.log(`HTML  ${r.htmlPath}`);
    console.log(`Páginas ${r.paginas}`);
    if (r.diagnostico?.orfaos.length) {
      console.warn(`! Título no pé da página: ${r.diagnostico.orfaos.join(", ")}`);
    }
    for (const img of r.diagnostico?.imagens || []) {
      console.warn(`! Imagem com ${img.largura}px de largura (mínimo 1000): ${img.nome}`);
    }
  } finally {
    await fecharMermaid();
  }
}
