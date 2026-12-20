#!/usr/bin/env node
/* homeostatica · QA editorial
 * Uso: node qa.mjs out/arquivo.html [out/outro.html ...]
 * Sai com código 1 se qualquer regra falhar.
 */
import fs from "node:fs/promises";
import path from "node:path";

const arquivos = process.argv.slice(2);
if (!arquivos.length) {
  console.error("Informe ao menos um HTML gerado: node qa.mjs out/arquivo.html");
  process.exit(2);
}

const textoVisivel = (html) =>
  html
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/g, " ")
    .replace(/\s+/g, " ");

/* Contenção visual: cada página de texto aceita no máximo dois blocos */
const COMPONENTES = new Set([
  "figura", "diagrama", "destaque", "numero", "citacao", "checklist",
  "passos", "comparacao", "definicao", "nota", "cols-2", "cols-3", "abertura",
]);

const paginasComExcesso = (html) => {
  const paginas = html.split('class="pagedjs_page_content"').slice(1);
  const excesso = [];
  paginas.forEach((pagina, i) => {
    const classes = [...pagina.matchAll(/class="([^"]*)"/g)].map((m) => m[1]);
    const total = classes.filter((c) =>
      c.split(/\s+/).some((token) => COMPONENTES.has(token)),
    ).length;
    if (total > 2) excesso.push(i + 1);
  });
  return excesso;
};

const regras = [
  {
    id: "travessao",
    desc: "Sem travessão nem meia-risca no texto",
    test: (html) => !/[—–]/.test(textoVisivel(html)),
  },
  {
    id: "dossie",
    // Regra de 02.04_DiretrizDeComunicacao.md: proibicao da palavra "dossie" aplica-se apenas a slides/decks
    desc: "Sem a palavra dossiê em decks/slides",
    test: (html, arquivo) => {
      const ehDeck = /\.deck\.html$/i.test(arquivo);
      return ehDeck ? !/dossi[êe]/i.test(textoVisivel(html)) : true;
    },
  },
  {
    id: "branco-puro",
    // Conforme 02.03_DesignSystem.md, #FFFFFF e permitido em PDFs de impressao via --color-print-white;
    // continua vetado como cor literal avulsa em decks e telas digitais.
    desc: "Sem branco puro literal fora de --color-print-white",
    test: (html) => {
      const semTokenPrint = html.replace(/--color-print-white:\s*#FFFFFF;/gi, "");
      return !/background[^;{}]*:\s*(#fff\b|#ffffff|white)\b/i.test(semTokenPrint);
    },
  },
  {
    id: "preto-puro",
    desc: "Sem preto puro em texto",
    test: (html) => !/(?<![-\w])color:\s*(#000\b|#000000|black)\b/i.test(html),
  },
  {
    id: "alt",
    desc: "Toda imagem tem texto alternativo",
    test: (html) => !/<img(?![^>]*\balt=)/i.test(html),
  },
  {
    id: "rodape",
    desc: "Rodapé com texto real renderizado por @bottom-left",
    test: (html) => {
      const bloco = html.match(/pagedjs_margin-bottom-left>\s*\.pagedjs_margin-content::after\s*\{([^}]*)\}/);
      if (!bloco) return false;
      const conteudo = bloco[1].match(/content:\s*"([^"]*)"/);
      return Boolean(conteudo && conteudo[1].trim().length > 2);
    },
  },
  {
    id: "numeracao",
    desc: "Numeração de página renderizada por @bottom-right",
    test: (html) => /pagedjs_margin-bottom-right>\s*\.pagedjs_margin-content::after\s*\{[^}]*counter\(page\)/.test(html),
  },
  {
    id: "diagrama",
    desc: "Todo diagrama Mermaid saiu em vetor, sem fallback",
    test: (html) => !/class="[^"]*diagrama-falhou/.test(html),
  },
  {
    id: "contencao",
    desc: "No máximo 2 componentes visuais por página",
    test: (html) => paginasComExcesso(html).length === 0,
    detalhe: (html) => {
      const paginas = paginasComExcesso(html);
      return paginas.length ? `páginas ${paginas.join(", ")}` : "";
    },
  },
  {
    id: "sumario",
    desc: "Todo link do sumário aponta para um id existente",
    test: (html) => {
      const alvos = [...html.matchAll(/class="toc-entrada"[^>]*href="#([^"]+)"/g)].map((m) => m[1]);
      if (!alvos.length) return true;
      const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]));
      return alvos.every((alvo) => ids.has(alvo));
    },
  },
  {
    id: "titulo",
    desc: "Título do documento declarado",
    test: (html) => /<title>[^<]{3,}<\/title>/i.test(html),
  },
];

let falhas = 0;
const linhas = [];

for (const arquivo of arquivos) {
  const html = await fs.readFile(arquivo, "utf8");
  for (const regra of regras) {
    const ok = regra.test(html, arquivo);
    if (!ok) falhas += 1;
    const detalhe = ok || !regra.detalhe ? "" : regra.detalhe(html);
    linhas.push({
      arquivo: path.basename(arquivo),
      regra: regra.id,
      resultado: ok ? "ok" : "FALHA",
      descricao: detalhe ? `${regra.desc} (${detalhe})` : regra.desc,
    });
  }
}

const larguraArquivo = Math.max(...linhas.map((l) => l.arquivo.length), 7);
const larguraRegra = Math.max(...linhas.map((l) => l.regra.length), 5);

console.log(
  `${"arquivo".padEnd(larguraArquivo)}  ${"regra".padEnd(larguraRegra)}  resultado  descrição`,
);
for (const l of linhas) {
  console.log(
    `${l.arquivo.padEnd(larguraArquivo)}  ${l.regra.padEnd(larguraRegra)}  ${l.resultado.padEnd(9)}  ${l.descricao}`,
  );
}

console.log(`\n${falhas === 0 ? "QA aprovado" : `QA reprovado: ${falhas} falha(s)`}`);
process.exit(falhas === 0 ? 0 : 1);
