---
tipo: plano
bloco: Núcleo
responsavel: Founder (Bruno) e Escritor do Cofre
status: concluido_tema2
resumo: Plano detalhado do Tema 2 — arquitetura de internacionalização PT/EN/ES extensível, desacoplamento entre idioma e checkout único BR, domínios GoDaddy via Cloudflare DNS Free e atualizações internas 4.1 no Vault.
revisado: 20/12/2026
tags:
  - plano
  - i18n
  - dominios
  - checkout
  - cloudflare
  - tema-2
---

# Plano de Execução — Tema 2: i18n, Domínios e Checkout Único

## 1. Objetivo e Escopo Fechado

Este plano estrutura a execução do **Tema 2** do roteiro macro da Homeostatica (`02_Homeostatica` + contrato técnico para `/Users/brunoblanco/saude-mental`):

1. **Internacionalização (`PT`, `EN`, `ES`, extensível):** preparar a plataforma para traduzir 100% da interface e do conteúdo para múltiplos idiomas desde o primeiro dia, adicionando novos idiomas futuros por configuração e dicionário, sem refatoração arquitetural.
2. **Desacoplamento `locale` × `market` (Checkout Único BR):** permitir que qualquer pessoa no Brasil alterne o idioma da tela para espanhol ou inglês mantendo o **mesmo checkout único brasileiro (`BRL`, `Guru + Pagar.me` via `PaymentService`)**.
3. **Domínios e detecção automática (`.com.br` e `.com`):** manter o registro na GoDaddy e delegar o DNS para **Cloudflare DNS (plano gratuito)** na frente da Vercel, habilitando detecção de país na borda (`CF-IPCountry`), SSL `Full (Strict)` e SEO internacional (`hreflang`).
4. **Atualizações internas 4.1 no Vault:** registrar a `ADR-003` e atualizar os documentos de compliance, protocolo de crise, mapa do site, arquitetura de banco, tech stack e catálogo de funcionalidades.

### Restrições preservadas

- As decisões vigentes de gateways de pagamento (`Guru + Pagar.me` no Brasil e `Stripe` para expansão internacional futura via `PaymentService`) em [[03.1.05_TechStack]] permanecem inalteradas.
- Os critérios comerciais de liberação da expansão internacional após validação de PMF no Brasil em [[02.01_Analytics]] permanecem inalterados.
- Nenhuma edição em documentos de negócio do Vault, artefatos BMAD ou código em `/Users/brunoblanco/saude-mental` ocorre antes da aprovação do **Gate 2A**.

## 2. Arquitetura Proposta

### 2.1 Desacoplamento `locale` × `market` (futura `ADR-003`)

- **`locale` (idioma da experiência):** controla textos de interface, metadados, formatação de datas/números e idioma de exibição do conteúdo (`pt`, `en`, `es`, extensível via novo arquivo de dicionário e inclusão em `SUPPORTED_LOCALES`).
- **`market` / `region_code` (mercado comercial e jurisdição):** controla moeda, gateway de pagamento e regras regulatórias aplicáveis (`BR` ativo no Dia 1). A ativação futura de `EU_UK`, `US_B2C` e `US_HIPAA` ocorre por configuração em `jurisdiction_policies` e *feature flag* no PostHog, respeitando os gatilhos comerciais de [[02.01_Analytics]], sem reescrever tecnologia.

### 2.2 Domínios e Precedência de Detecção (GoDaddy → Cloudflare DNS Free → Vercel)

- **Estratégia de infraestrutura:** os domínios permanecem registrados na GoDaddy; delegam-se apenas os *Nameservers* DNS para o **Cloudflare DNS (Free)**, preservando registros MX de e-mail. Isso entrega proteção DDoS, SSL `Full (Strict)` e o cabeçalho gratuito `CF-IPCountry` na borda, sem necessidade de API paga de geolocalização.
- **Precedência determinística de idioma (4 níveis):**
  1. **Escolha explícita do usuário:** cookie `homeostatica_locale` ou preferência salva no perfil, acionada pelo seletor de idioma visível na Navbar/Footer e no `AppShell`.
  2. **Prefixo explícito na URL:** quando a rota indicar idioma (`/en/...`, `/es/...`, `/pt/...`).
  3. **Domínio + navegador/país na 1ª visita:** `.com.br` assume `pt-BR` como padrão; `.com` avalia `Accept-Language` e `CF-IPCountry`, com fallback em `en`.
  4. **Desacoplamento territorial de checkout e conformidade:** `CF-IPCountry === 'BR'` mantém o checkout BR padrão em qualquer idioma; `CF-IPCountry !== 'BR'` aciona aviso territorial, regras aplicáveis de cookies/privacidade no Mapeamento Inicial e linhas de crise locais.

### 2.3 Arquitetura i18n para Next.js 16 (App Router)

- **Biblioteca recomendada:** `next-intl` (suporte nativo a Server Components, formatação `Intl` compatível com o utilitário já existente em `src/lib/date.ts` e geração de tags `hreflang` para SEO/AEO/GEO). Na etapa de implementação em código, validar a convenção vigente do Next.js 16 (`proxy.ts` vs. `middleware.ts`).
- **Namespaces de dicionários (`messages/{locale}/`):**
  - `common.json` (navegação, botões, formulários, seletores e estados de sistema)
  - `public.json` (home, pessoas, empresas, sobre, termos e avisos)
  - `mapping.json` (mapeamento inicial, completo e folha de resultados)
  - `dashboard.json` (área logada, diário, comunidade, jornada, relatórios e paywall)
  - `emotions.json` (5 grupos, 14 emoções canônicas e `Estresse Clínico` B2H)
  - `crisis.json` (textos de acolhimento, avisos e linhas de apoio por país/idioma)
- **Conteúdo dinâmico e preparação para o Tema 3 (Blog):**
  - Artigos e categorias do Blog nascem com `locale` e `translation_group_id` para gerar vínculos `hreflang` automáticos entre idiomas.
  - Vídeos, áudios e dossiês recebem metadado `locale`. Traduções de conteúdo científico lastreado em fontes do NotebookLM utilizam exclusivamente o motor do NotebookLM.
- **Achado de código registrado para a implementação:** `saude-mental/src/app/layout.tsx` mantém atualmente `<html lang="pt-BR">` estático e metadata legado `"Alento — Saúde Emocional"`.

## 3. Gate 2A — Decisões Obrigatórias do Fundador

Responda aos 4 pontos abaixo antes do início das alterações do Tema 2:

| Código | Decisão necessária | Opção A (Recomendada) | Opção B |
| :--- | :--- | :--- | :--- |
| **Q2.1** | Domínios exatos na GoDaddy e formato de URL | Confirmar os domínios exatos (ex.: `homeostatica.com.br` e `homeostatica.com`). No `.com.br`: `pt-BR` na raiz (`/`, `/pessoas`, `/blog/...`) aceitando `/es/...` e `/en/...`. No `.com`: prefixos `/en/...`, `/es/...`, `/pt/...` com detecção automática na raiz e `hreflang` cruzado. | Ambos os domínios usam prefixos explícitos `/pt`, `/en`, `/es` em todas as rotas. |
| **Q2.2** | Variante linguística de Espanhol e Inglês | Espanhol neutro latino-americano (`es` / `es-419`) e Inglês internacional/americano (`en` / `en-US`). | Espanhol da Espanha (`es-ES`) e/ou Inglês britânico (`en-GB`). |
| **Q2.3** | Fluxo de compra para visitantes fora do Brasil (`CF-IPCountry !== 'BR'`) antes da expansão comercial | Exibe a página de vendas no idioma escolhido com aviso transparente de faturamento atual em **BRL (checkout Brasil)** e link alternativo para **Lista de Espera Internacional**. | Bloqueio suave do checkout fora do BR, permitindo navegação completa, blog e Mapeamento Inicial, exibindo apenas a **Lista de Espera Internacional** na compra. |
| **Q2.4** | Escopo de implementação técnica no Tema 2 (Documentação vs. Código) | Executar 100% da arquitetura, `ADR-003`, atualizações internas 4.1 no Vault, especificação técnica e guia GoDaddy → Cloudflare DNS Free, mantendo o código do protótipo congelado até concluir Blog (Tema 3) e Design System (Tema 4). | Além da Opção A, instalar `next-intl` e criar o *scaffolding* `messages/{pt,en,es}/` + seletor de idioma na Navbar/Footer e ajuste de `layout.tsx` em `saude-mental` agora. |

## 4. Lista Exata de Arquivos a Ler e Editar (após Gate 2A)

### Vault (`02_Homeostatica`)

- `00_Nucleo/00.05_Decisoes.md` — registrar `ADR-003` formalizando o desacoplamento `locale` × `market=BR`.
- `01_Estrategia/01.12_Regulatorio.md` — atualizar *Prontidão internacional* com visitantes internacionais no `.com`, aviso comercial BR, consentimento de cookies/privacidade no Mapeamento Inicial fora do BR, canais de crise parametrizados e pendência jurídica `⚖️`.
- `03_Operacional/03.7_AtendimentoEComunidade/03.7.02_ProtocoloDeCrise.md` — adicionar tabela parametrizada de linhas de crise por país/idioma (`BR`, `US`, `ES`, `PT`, `MX`, `AR`, `CO`, `CL` + fallback global `findahelpline.com`) e requisito de listas determinísticas de palavras-chave em `pt`/`en`/`es` (com `⚖️`).
- `03_Operacional/03.1_ProdutoTecnologia/03.1.06_MapaDoSite.md` — adicionar seção de domínios (`.com.br`/`.com`), `locale`, `CF-IPCountry`, seletor de idioma e rotas multilíngues preparando os 4 blocos do Blog (Tema 3).
- `03_Operacional/03.1_ProdutoTecnologia/03.1.09_ArquiteturaBancoECompliance.md` — explicitar separação entre `ui_locale` (preferência de idioma) e `billing_market` / `region_code` (`BR` inicial), uso de `CF-IPCountry` na borda e consentimento de cookies fora do BR.
- `03_Operacional/03.1_ProdutoTecnologia/03.1.05_TechStack.md` — incluir `Cloudflare DNS (Free)` (delegado da GoDaddy) e `next-intl` (camada i18n) preservando gateways, banco e analytics.
- `03_Operacional/03.1_ProdutoTecnologia/03.1.11_CatalogoDeFuncionalidades.md` — registrar requisito transversal de i18n (`PT/EN/ES` extensível + seletor de idioma + `locale` desacoplado de `market=BR`).
- `03_Operacional/03.1_ProdutoTecnologia/03.1.12_ArquiteturaI18nEDominios.md` *(novo arquivo técnico enxuto)* — contrato técnico completo de i18n (`next-intl`, namespaces, `hreflang`, fallback) e checklist não-técnico GoDaddy → Cloudflare DNS Free → Vercel preservando registros MX/e-mail.
- `03_Operacional/03.1_ProdutoTecnologia/03.1.00_mapa.md` e `00_Nucleo/00.02_IndiceDePerguntas.md` — propagar o novo arquivo `03.1.12_ArquiteturaI18nEDominios.md`.

### Repositório de Produto (`/Users/brunoblanco/saude-mental`)

- **Se Q2.4 = Opção A:** atualizar apenas `PROJECT_STATE.md` e incluir checagem determinística opcional em `scripts/audit_sync.py`, mantendo telas congeladas.
- **Se Q2.4 = Opção B:** instalar `next-intl`, configurar roteamento/proxy compatível com Next.js 16, criar `messages/{pt,en,es}/common.json`, adicionar seletor de idioma na `Navbar`/`Footer` e corrigir `<html lang>` + título legado em `src/app/layout.tsx`.

## 5. Checklist de Tarefas Numeradas

- [x] 2.1 Validar respostas do fundador no **Gate 2A** (`Q2.1`–`Q2.4`).
  - **Q2.1:** `homeostatica.com.br` e `homeostatica.com` — **Opção A** (`.com.br` com `pt-BR` na raiz aceitando `/es` e `/en`; `.com` com prefixos `/en`, `/es`, `/pt` e `hreflang` cruzado).
  - **Q2.2:** **Opção A** (`es-419` neutro LATAM e `en-US` internacional).
  - **Q2.3:** **Opção A refinada** — **sem travar venda**: exibe aviso transparente de cobrança em **BRL (checkout Brasil)** e de que os **conteúdos em áudio e vídeo ainda estão em português**; quem quiser segue normalmente para a compra e quem preferir aguardar entra opcionalmente na **Lista de Espera Internacional**.
  - **Q2.4:** **Opção A** — documentação e arquitetura completas no Vault, mantendo o código do protótipo em `saude-mental` congelado até concluir Blog (Tema 3) e Design System (Tema 4).
- [x] 2.2 Registrar `ADR-003` em `00_Nucleo/00.05_Decisoes.md`.
- [x] 2.3 Atualizar `01_Estrategia/01.12_Regulatorio.md` (visitantes internacionais, cookies `.com`, aviso comercial BR, linhas de crise parametrizadas e `⚖️`).
- [x] 2.4 Atualizar `03_Operacional/03.7_AtendimentoEComunidade/03.7.02_ProtocoloDeCrise.md` com tabela parametrizada de crise por país/idioma e requisito de palavras-chave `pt/en/es`.
- [x] 2.5 Criar `03_Operacional/03.1_ProdutoTecnologia/03.1.12_ArquiteturaI18nEDominios.md` (contrato `next-intl`, namespaces, `hreflang`, fallback e guia passo a passo GoDaddy → Cloudflare DNS Free → Vercel) e propagar `03.1.00_mapa.md` e `00_Nucleo/00.02_IndiceDePerguntas.md`.
- [x] 2.6 Atualizar `03.1.05_TechStack.md`, `03.1.06_MapaDoSite.md`, `03.1.09_ArquiteturaBancoECompliance.md` e `03.1.11_CatalogoDeFuncionalidades.md` mantendo intactas as decisões de gateways e expansão comercial.
- [x] 2.7 *(Condicional à Q2.4)* Atualizar `saude-mental/PROJECT_STATE.md` (Opção A — código mantido congelado).
- [x] 2.8 Executar auditoria determinística (`auditoria/auditar_conteudo.py`, `scripts/audit_sync.py` e, se houver alteração de código, `npm run build`) mais revisão independente de diff. *(Aprovado: 0 apontamentos, `AUDIT_SYNC: OK`, auditor independente `VERDICT: APPROVED`.)*
- [x] 2.9 Atualizar `PROJECT_STATE.md`, realizar commit/push via SSH e solicitar autorização do fundador para arquivar o plano do Tema 2 e avançar ao **Tema 3** (Blog/CMS + SEO/AEO/GEO + Sobre).

## 6. Critério de Conclusão

- `ADR-003` e todas as atualizações 4.1 publicadas no Vault sem alterar `02.01_Analytics.md` nem as decisões de gateways/PMF em `03.1.05_TechStack.md`.
- Especificação `03.1.12_ArquiteturaI18nEDominios.md` concluída com guia GoDaddy → Cloudflare DNS Free pronto para execução pelo fundador.
- `python3 auditoria/auditar_conteudo.py` com 0 apontamentos (`audit_sync.py` e `npm run build` verdes quando aplicável).
- `PROJECT_STATE.md` atualizado e `<= 6 KB` em ambos os repositórios, com commits sincronizados em `origin/main`.

## Histórico de alterações

- 20/12/2026: Execução documental completa do Tema 2 após aprovação do Gate 2A (`Q2.1`–`Q2.4`, Opção A + aviso transparente de áudio/vídeo em português sem travar venda).
- 20/12/2026: Criação do plano detalhado do Tema 2 aguardando respostas e aprovação do fundador no Gate 2A.
