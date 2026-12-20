/* Gera PPTX nativo editavel a partir do HTML dos slides do Marp.
 * Mede o layout real no Chrome (fontes, caixas, cores) e reconstroi cada
 * elemento como caixa de texto, forma ou tabela do PowerPoint.
 */
import { pathToFileURL } from "node:url";
import puppeteer from "puppeteer-core";
import PptxGenJS from "pptxgenjs";

const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const PX_POR_POL = 96;
const PX_PARA_PT = 0.75;
const inPx = (px) => px / PX_POR_POL;
const pt = (px) => px * PX_PARA_PT;

export async function gerarDeckPptx(htmlPath, pptxPath) {
  const slides = await medirDeck(htmlPath);
  const pptx = new PptxGenJS();
  const largura = slides[0].largura;
  const altura = slides[0].altura;

  pptx.defineLayout({ name: "DECK_16x9", width: inPx(largura), height: inPx(altura) });
  pptx.layout = "DECK_16x9";
  pptx.author = "homeostatica";
  pptx.company = "homeostatica";
  pptx.subject = "Deck 16:9 da Colecao Emocao Unica";

  for (const slideMedido of slides) {
    const slide = pptx.addSlide();
    const fundoSlide = corHex(slideMedido.fundo, "FAF7F2");
    slide.background = { color: fundoSlide };

    // Fio dourado do topo (section::before)
    if (slideMedido.fioTopo) {
      const fio = slideMedido.fioTopo;
      adicionarRetangulo(slide, pptx, fio, fio.cor, fundoSlide, "Fio dourado");
    }

    for (const item of slideMedido.itens) {
      if (item.tipo === "texto") {
        adicionarTexto(slide, item, fundoSlide);
      } else if (item.tipo === "fio") {
        adicionarRetangulo(
          slide,
          pptx,
          { x: item.rect.x, y: item.rect.y, w: item.rect.w, h: item.rect.h },
          item.cor,
          fundoSlide,
          "Fio dourado",
        );
      } else if (item.tipo === "bloco") {
        adicionarBloco(slide, pptx, item, fundoSlide);
      } else if (item.tipo === "lista") {
        adicionarLista(slide, pptx, item, fundoSlide);
      } else if (item.tipo === "tabela") {
        adicionarTabela(slide, pptx, item, fundoSlide);
      } else if (item.tipo === "imagem") {
        adicionarImagem(slide, item);
      }
    }

    if (slideMedido.paginacao) {
      const p = slideMedido.paginacao;
      const cor = mesclar(p.cor, fundoSlide, p.opacidade);
      slide.addText(p.texto, {
        x: inPx(p.x),
        y: inPx(p.y),
        w: inPx(120),
        h: inPx(p.alturaLinha + 6),
        fontFace: p.fonte,
        fontSize: pt(p.tamanho),
        bold: p.peso >= 600,
        color: cor,
        align: "left",
        valign: "top",
        margin: 0,
        lineSpacing: pt(p.alturaLinha),
        charSpacing: p.espacamento ? pt(p.espacamento) : undefined,
        fit: "none",
        wrap: false,
        isTextBox: true,
        objectName: "Numero do slide",
      });
    }
  }

  await pptx.writeFile({ fileName: pptxPath });
  return { slides: slides.length, pptxPath };
}

/* ------------------------------------------------------------- medicao */

async function medirDeck(htmlPath) {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: true,
    args: ["--no-sandbox", "--allow-file-access-from-files"],
  });
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 1280, height: 720, deviceScaleFactor: 1 });
    await page.goto(pathToFileURL(htmlPath).href, { waitUntil: "load", timeout: 60000 });
    await page.evaluate(() => document.fonts.ready);

    return await page.evaluate(() => {
      const numero = (v) => {
        const n = parseFloat(v);
        return Number.isFinite(n) ? n : 0;
      };
      const familia = (v) =>
        v.split(",")[0].trim().replace(/^["']|["']$/g, "");
      const estiloBase = (el, opacAncestral) => {
        const cs = getComputedStyle(el);
        const alturaLinha =
          cs.lineHeight === "normal" ? numero(cs.fontSize) * 1.2 : numero(cs.lineHeight);
        return {
          fonte: familia(cs.fontFamily),
          tamanho: numero(cs.fontSize),
          peso: parseInt(cs.fontWeight, 10) || 400,
          italico: cs.fontStyle === "italic",
          cor: cs.color,
          alturaLinha,
          espacamento: cs.letterSpacing === "normal" ? 0 : numero(cs.letterSpacing),
          alinhamento:
            cs.textAlign === "start" || cs.textAlign === "left"
              ? "left"
              : cs.textAlign === "end"
                ? "right"
                : cs.textAlign === "center"
                  ? "center"
                  : "left",
          transformacao: cs.textTransform,
          opacidade: opacAncestral * (parseFloat(cs.opacity) || 1),
        };
      };

      const rectRel = (el, sr) => {
        const r = el.getBoundingClientRect();
        return { x: r.x - sr.x, y: r.y - sr.y, w: r.width, h: r.height };
      };

      const coletarRuns = (el, opacAncestral) => {
        const brutos = [];
        const visitar = (atual, opacPai) => {
          const cs = getComputedStyle(atual);
          const opacAtual = opacPai * (parseFloat(cs.opacity) || 1);
          for (const filho of atual.childNodes) {
            if (filho.nodeType === 3) {
              const texto = filho.nodeValue.replace(/\s+/g, " ");
              if (!texto) continue;
              const maiuscula = cs.textTransform === "uppercase";
              const link = atual.closest("a");
              brutos.push({
                texto: maiuscula ? texto.toUpperCase() : texto,
                negrito: (parseInt(cs.fontWeight, 10) || 400) >= 600,
                italico: cs.fontStyle === "italic",
                cor: cs.color,
                fonte: familia(cs.fontFamily),
                tamanho: numero(cs.fontSize),
                espacamento: cs.letterSpacing === "normal" ? 0 : numero(cs.letterSpacing),
                opacidade: opacAtual,
                sublinhado: cs.textDecorationLine.includes("underline"),
                href: link ? link.getAttribute("href") : null,
              });
            } else if (filho.nodeType === 1) {
              if (filho.tagName === "BR") {
                brutos.push({ quebra: true });
              } else {
                visitar(filho, opacAtual);
              }
            }
          }
        };
        visitar(el, opacAncestral);

        const runs = [];
        for (const bruto of brutos) {
          if (bruto.quebra) {
            if (runs.length) runs[runs.length - 1].quebra = true;
            continue;
          }
          const anterior = runs[runs.length - 1];
          const mesmaAssinatura =
            anterior &&
            anterior.negrito === bruto.negrito &&
            anterior.italico === bruto.italico &&
            anterior.cor === bruto.cor &&
            anterior.fonte === bruto.fonte &&
            anterior.tamanho === bruto.tamanho &&
            anterior.opacidade === bruto.opacidade &&
            anterior.sublinhado === bruto.sublinhado &&
            anterior.href === bruto.href;
          if (mesmaAssinatura) {
            anterior.texto += bruto.texto;
          } else {
            runs.push({ ...bruto });
          }
        }
        if (runs.length) {
          runs[0].texto = runs[0].texto.replace(/^\s+/, "");
          runs[runs.length - 1].texto = runs[runs.length - 1].texto.replace(/\s+$/, "");
        }
        return runs.filter((r) => r.texto && r.texto.length);
      };

      const medirTabela = (table, sr, opacAncestral) => {
        const linhas = [];
        for (const tr of table.querySelectorAll("tr")) {
          const csTr = getComputedStyle(tr);
          const linha = [];
          for (const cel of tr.children) {
            const cs = getComputedStyle(cel);
            const r = rectRel(cel, sr);
            linha.push({
              rect: r,
              fundo: cs.backgroundColor,
              fundoLinha: csTr.backgroundColor,
              padding: [
                numero(cs.paddingTop),
                numero(cs.paddingRight),
                numero(cs.paddingBottom),
                numero(cs.paddingLeft),
              ],
              bordaBaixo: {
                largura: numero(cs.borderBottomWidth),
                cor: cs.borderBottomColor,
              },
              estilo: estiloBase(cel, opacAncestral),
              runs: coletarRuns(cel, opacAncestral),
            });
          }
          linhas.push(linha);
        }
        return { tipo: "tabela", rect: rectRel(table, sr), linhas };
      };

      const medirSecao = (sec) => {
        const sr = sec.getBoundingClientRect();
        const csSec = getComputedStyle(sec);
        const itens = [];

        const caminhar = (el, opacAncestral) => {
          for (const filho of el.children) {
            const tag = filho.tagName.toLowerCase();
            const cs = getComputedStyle(filho);
            const opacFilhos = opacAncestral * (parseFloat(cs.opacity) || 1);

            if (tag === "table") {
              itens.push(medirTabela(filho, sr, opacAncestral));
              continue;
            }
            if (tag === "img") {
              itens.push({
                tipo: "imagem",
                rect: rectRel(filho, sr),
                src: filho.currentSrc || filho.src,
                alt: filho.alt || "",
              });
              continue;
            }
            if (tag === "blockquote") {
              const rect = rectRel(filho, sr);
              const fundo = cs.backgroundColor;
              const larguraFio = numero(cs.borderLeftWidth);
              const temFundo = fundo && fundo !== "rgba(0, 0, 0, 0)" && fundo !== "transparent";
              if (temFundo || larguraFio > 0) {
                itens.push({
                  tipo: "bloco",
                  rect,
                  fundo,
                  raio: numero(cs.borderTopLeftRadius),
                  fioEsq:
                    larguraFio > 0
                      ? { largura: larguraFio, cor: cs.borderLeftColor }
                      : null,
                });
              }
              caminhar(filho, opacFilhos);
              continue;
            }
            if (tag === "ul" || tag === "ol") {
              let ordem = 0;
              for (const li of filho.children) {
                if (li.tagName.toLowerCase() !== "li") continue;
                ordem += 1;
                const csLi = getComputedStyle(li);
                const marker = getComputedStyle(li, "::marker");
                itens.push({
                  tipo: "lista",
                  ordenada: tag === "ol",
                  ordem,
                  rect: rectRel(li, sr),
                  estilo: estiloBase(li, opacAncestral),
                  runs: coletarRuns(li, opacAncestral),
                  marcador: {
                    cor: marker.color,
                    tamanho: numero(marker.fontSize) || numero(csLi.fontSize),
                  },
                });
              }
              continue;
            }
            if (tag === "div" && filho.classList.contains("colunas")) {
              for (const col of filho.children) {
                const ccs = getComputedStyle(col);
                const cr = rectRel(col, sr);
                const fio = numero(ccs.borderTopWidth);
                if (fio > 0) {
                  itens.push({
                    tipo: "fio",
                    rect: { x: cr.x, y: cr.y, w: cr.w, h: fio },
                    cor: ccs.borderTopColor,
                  });
                }
                caminhar(col, opacAncestral * (parseFloat(ccs.opacity) || 1));
              }
              continue;
            }
            if (["h1", "h2", "h3", "h4", "p", "figcaption"].includes(tag)) {
              itens.push({
                tipo: "texto",
                papel: tag,
                rect: rectRel(filho, sr),
                estilo: estiloBase(filho, opacAncestral),
                runs: coletarRuns(filho, opacAncestral),
              });
              continue;
            }
            caminhar(filho, opacFilhos);
          }
        };
        caminhar(sec, 1);

        let fioTopo = null;
        const antes = getComputedStyle(sec, "::before");
        if (antes.content && antes.content !== "none") {
          const w = numero(antes.width);
          const h = numero(antes.height);
          if (w > 0 && h > 0) {
            fioTopo = {
              x: numero(antes.left),
              y: numero(antes.top),
              w,
              h,
              cor: antes.backgroundColor,
            };
          }
        }

        let paginacao = null;
        const depois = getComputedStyle(sec, "::after");
        const conteudo = (depois.content || "").replace(/^["']|["']$/g, "");
        if (conteudo && conteudo !== "none") {
          const texto = sec.getAttribute("data-marpit-pagination") || conteudo;
          const tamanho = numero(depois.fontSize);
          const alturaLinha =
            depois.lineHeight === "normal" ? tamanho : numero(depois.lineHeight);
          const bottom = numero(depois.bottom);
          paginacao = {
            texto,
            x: numero(depois.left),
            y: sr.height - bottom - alturaLinha,
            alturaLinha,
            fonte: familia(depois.fontFamily),
            tamanho,
            peso: parseInt(depois.fontWeight, 10) || 400,
            cor: depois.color,
            espacamento: depois.letterSpacing === "normal" ? 0 : numero(depois.letterSpacing),
            opacidade: parseFloat(depois.opacity) || 1,
          };
        }

        return {
          largura: sr.width,
          altura: sr.height,
          fundo: csSec.backgroundColor,
          fioTopo,
          itens,
          paginacao,
        };
      };

      return [...document.querySelectorAll("section")].map(medirSecao);
    });
  } finally {
    await browser.close();
  }
}

/* ------------------------------------------------------------ composicao */

function parseCor(valor) {
  if (!valor) return { r: 0, g: 0, b: 0, a: 0 };
  const texto = String(valor).trim().replace(/^#/, "");
  if (/^[0-9a-fA-F]{6}$/.test(texto)) {
    return {
      r: parseInt(texto.slice(0, 2), 16),
      g: parseInt(texto.slice(2, 4), 16),
      b: parseInt(texto.slice(4, 6), 16),
      a: 1,
    };
  }
  if (/^[0-9a-fA-F]{3}$/.test(texto)) {
    return {
      r: parseInt(texto[0] + texto[0], 16),
      g: parseInt(texto[1] + texto[1], 16),
      b: parseInt(texto[2] + texto[2], 16),
      a: 1,
    };
  }
  const m = String(valor).match(/rgba?\(([^)]+)\)/);
  if (!m) return { r: 0, g: 0, b: 0, a: 0 };
  const p = m[1].split(/[,\s/]+/).filter(Boolean).map(Number);
  return { r: p[0] || 0, g: p[1] || 0, b: p[2] || 0, a: p.length > 3 ? p[3] : 1 };
}

function paraHex({ r, g, b }) {
  return [r, g, b]
    .map((v) => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, "0"))
    .join("")
    .toUpperCase();
}

function corHex(valor, padrao) {
  const c = parseCor(valor);
  if (!c.a) return padrao;
  return paraHex(c);
}

function mesclar(cor, fundoHex, opacidade = 1) {
  const fg = parseCor(cor);
  const bg = parseCor(fundoHex);
  const a = (Number.isFinite(fg.a) ? fg.a : 1) * (Number.isFinite(opacidade) ? opacidade : 1);
  return paraHex({
    r: fg.r * a + bg.r * (1 - a),
    g: fg.g * a + bg.g * (1 - a),
    b: fg.b * a + bg.b * (1 - a),
  });
}

const semLinha = (cor) => ({ color: cor, transparency: 100 });

function adicionarRetangulo(slide, pptx, rect, cor, fundoSlide, nome) {
  const corHexVal = corHex(cor, "EDC967");
  slide.addShape(pptx.ShapeType.rect, {
    x: inPx(rect.x),
    y: inPx(rect.y),
    w: inPx(Math.max(rect.w, 0.5)),
    h: inPx(Math.max(rect.h, 0.5)),
    fill: { color: corHexVal },
    line: semLinha(corHexVal),
    objectName: nome,
  });
}

function adicionarBloco(slide, pptx, item, fundoSlide) {
  const { rect } = item;
  if (item.fundo && item.fundo !== "rgba(0, 0, 0, 0)" && item.fundo !== "transparent") {
    const fill = mesclar(item.fundo, fundoSlide);
    const raio = item.raio > 0 ? inPx(item.raio) : 0;
    slide.addShape(
      raio > 0 ? pptx.ShapeType.roundRect : pptx.ShapeType.rect,
      {
        x: inPx(rect.x),
        y: inPx(rect.y),
        w: inPx(rect.w),
        h: inPx(rect.h),
        fill: { color: fill },
        line: semLinha(fill),
        rectRadius: raio > 0 ? raio : undefined,
        objectName: "Bloco de citacao",
      },
    );
  }
  if (item.fioEsq) {
    const cor = mesclar(item.fioEsq.cor, fundoSlide);
    slide.addShape(pptx.ShapeType.rect, {
      x: inPx(rect.x),
      y: inPx(rect.y),
      w: inPx(item.fioEsq.largura),
      h: inPx(rect.h),
      fill: { color: cor },
      line: semLinha(cor),
      objectName: "Fio lateral",
    });
  }
}

function opcoesRuns(run, slideBg) {
  const opcoes = {
    bold: run.negrito,
    italic: run.italico,
    color: mesclar(run.cor, slideBg, run.opacidade),
    fontFace: run.fonte,
    fontSize: pt(run.tamanho),
  };
  if (run.espacamento) opcoes.charSpacing = pt(run.espacamento);
  if (run.sublinhado) opcoes.underline = { style: "sng" };
  if (run.href) opcoes.hyperlink = { tooltip: run.href, url: run.href };
  return opcoes;
}

function textoRuns(runs) {
  return runs.map((r) => r.texto).join("");
}

function adicionarTexto(slide, item, fundoSlide) {
  const st = item.estilo;
  if (!item.runs.length) return;
  const cor = mesclar(st.cor, fundoSlide, st.opacidade);
  const runs = item.runs.map((run, i) => ({
    text: run.texto,
    options: {
      ...opcoesRuns(run, fundoSlide),
      breakLine: run.quebra && i < item.runs.length - 1,
    },
  }));
  slide.addText(runs, {
    x: inPx(item.rect.x),
    y: inPx(item.rect.y),
    w: inPx(item.rect.w + 6),
    h: inPx(item.rect.h + st.alturaLinha * 0.5 + 6),
    fontFace: st.fonte,
    fontSize: pt(st.tamanho),
    bold: st.peso >= 600,
    italic: st.italico,
    color: cor,
    align: st.alinhamento,
    valign: "top",
    margin: 0,
    lineSpacing: pt(st.alturaLinha),
    charSpacing: st.espacamento ? pt(st.espacamento) : undefined,
    fit: "none",
    wrap: true,
    isTextBox: true,
    objectName: `${item.papel}: ${textoRuns(item.runs).slice(0, 48)}`,
  });
}

function adicionarLista(slide, pptx, item, fundoSlide) {
  const st = item.estilo;
  if (!item.runs.length) return;
  const corTexto = mesclar(st.cor, fundoSlide, st.opacidade);
  const runs = item.runs.map((run, i) => ({
    text: run.texto,
    options: {
      ...opcoesRuns(run, fundoSlide),
      breakLine: run.quebra && i < item.runs.length - 1,
    },
  }));
  slide.addText(runs, {
    x: inPx(item.rect.x),
    y: inPx(item.rect.y),
    w: inPx(item.rect.w + 6),
    h: inPx(item.rect.h + st.alturaLinha * 0.5 + 6),
    fontFace: st.fonte,
    fontSize: pt(st.tamanho),
    bold: st.peso >= 600,
    italic: st.italico,
    color: corTexto,
    align: st.alinhamento,
    valign: "top",
    margin: 0,
    lineSpacing: pt(st.alturaLinha),
    charSpacing: st.espacamento ? pt(st.espacamento) : undefined,
    fit: "none",
    wrap: true,
    isTextBox: true,
    objectName: `Item de lista: ${textoRuns(item.runs).slice(0, 44)}`,
  });

  const corMarcador = corHex(item.marcador.cor, "EDC967");
  if (item.ordenada) {
    slide.addText(String(item.ordem), {
      x: inPx(item.rect.x - 44),
      y: inPx(item.rect.y),
      w: inPx(34),
      h: inPx(item.rect.h + 6),
      fontFace: st.fonte,
      fontSize: pt(st.tamanho),
      color: corMarcador,
      align: "right",
      valign: "top",
      margin: 0,
      lineSpacing: pt(st.alturaLinha),
      fit: "none",
      wrap: false,
      isTextBox: true,
      objectName: "Marcador de lista",
    });
  } else {
    const diametro = st.tamanho * 0.3235;
    const centroX = item.rect.x - st.tamanho * 0.6618;
    const centroY = item.rect.y + st.alturaLinha / 2;
    slide.addShape(pptx.ShapeType.ellipse, {
      x: inPx(centroX - diametro / 2),
      y: inPx(centroY - diametro / 2),
      w: inPx(diametro),
      h: inPx(diametro),
      fill: { color: corMarcador },
      line: semLinha(corMarcador),
      objectName: "Marcador de lista",
    });
  }
}

function adicionarTabela(slide, pptx, item, fundoSlide) {
  const linhas = item.linhas;
  if (!linhas.length) return;

  const primeira = linhas[0];
  const colW = primeira.map((cel) => inPx(cel.rect.w));
  const rowH = linhas.map((linha) => inPx(linha[0].rect.h));

  const rows = linhas.map((linha) =>
    linha.map((cel) => {
      const st = cel.estilo;
      const bgLinha =
        cel.fundoLinha && cel.fundoLinha !== "rgba(0, 0, 0, 0)"
          ? mesclar(cel.fundoLinha, fundoSlide)
          : fundoSlide;
      const bgCel =
        cel.fundo && cel.fundo !== "rgba(0, 0, 0, 0)"
          ? mesclar(cel.fundo, bgLinha)
          : bgLinha;
      const corTexto = mesclar(st.cor, bgCel, st.opacidade);
      const opcoesCel = {
        fontFace: st.fonte,
        fontSize: pt(st.tamanho),
        bold: st.peso >= 600,
        italic: st.italico,
        color: corTexto,
        align: st.alinhamento,
        valign: "top",
        margin: [
          inPx(cel.padding[0]),
          inPx(cel.padding[1]),
          inPx(cel.padding[2]),
          inPx(cel.padding[3]),
        ],
        fill: { color: bgCel },
        border: [
          { type: "none" },
          { type: "none" },
          cel.bordaBaixo.largura > 0
            ? {
                type: "solid",
                color: mesclar(cel.bordaBaixo.cor, bgCel),
                pt: pt(cel.bordaBaixo.largura),
              }
            : { type: "none" },
          { type: "none" },
        ],
        lineSpacing: pt(st.alturaLinha),
      };
      if (st.espacamento) opcoesCel.charSpacing = pt(st.espacamento);
      const texto = cel.runs.length
        ? cel.runs.map((run) => ({
            text: run.texto,
            options: opcoesRuns(run, bgCel),
          }))
        : "";
      return { text: texto, options: opcoesCel };
    }),
  );

  slide.addTable(rows, {
    x: inPx(item.rect.x),
    y: inPx(item.rect.y),
    w: inPx(item.rect.w),
    colW,
    rowH,
    margin: 0,
    valign: "top",
    autoPage: false,
    objectName: "Tabela",
  });
}

function adicionarImagem(slide, item) {
  if (!item.src) return;
  let caminho = item.src;
  if (caminho.startsWith("file://")) {
    caminho = decodeURIComponent(new URL(caminho).pathname);
  }
  slide.addImage({
    path: caminho,
    x: inPx(item.rect.x),
    y: inPx(item.rect.y),
    w: inPx(item.rect.w),
    h: inPx(item.rect.h),
    altText: item.alt || "Imagem",
  });
}
