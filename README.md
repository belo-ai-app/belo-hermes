# Belo AI for Hermes Agent

**Data analysis you can verify — in Telegram, WhatsApp, and the Hermes CLI.**

What drove the change in your numbers? Ask Hermes. Belo runs your analysis in SQL, R, or Python and returns a phone-sized chart, table, or dashboard card directly in chat — carrying the title, subtitle, verified source credit, and QR code — with a concise short link to the full result page. Open the link or ask for the **pocket methodology PDF (A5)** to trace every figure back to its source, inspect the exact executed code, and review any **Read before sharing** caveats.

![Belo AI for Hermes Agent](docs/media/banner.png)

## Instant access to Belo Lake (zero database setup)

Every connected Belo account gets immediate read access to **Belo Lake** — official economic and public statistics ready to query in SQL, R, or Python without managing API keys or schemas:

- **FRED** (Federal Reserve Economic Data)
- **Eurostat**, **OECD**, **ECB**, and **BIS**
- **World Bank** and **Google Data Commons**
- **IBGE** and **Banco Central do Brasil (BCB)**

Compare inflation across countries, track labor markets, map regional indicators, or run statistical tests, regressions, and time-series analyses in R or Python.

## Bring your own data

- **Files**: pass CSV, Excel, Parquet, or Arrow/Feather files (up to 25 MiB) directly from chat, or analyze saved SPSS (`.sav`, `.zsav`) and Stata (`.dta`) datasets in Belo.
- **Connected databases & cloud folders**: query PostgreSQL, MySQL, SQL Server, Oracle, ClickHouse, BigQuery, Google Drive, and OneDrive through your existing Belo workspace permissions.
- **Saved work & recurring Playbooks**: search your Belo Library, chain earlier results into new analyses, or draft a private scheduled Playbook (`beloCreatePlaybook`) with a direct review link.

## Install

1. Install and enable this plugin (registers the `belo:belo` delivery skill plus `/belo` and `hermes belo` setup helpers):

   ```bash
   hermes plugins install belo
   hermes plugins enable belo
   ```

2. Connect Belo's hosted Streamable HTTP MCP server (`https://belo.ai/mcp`) with OAuth 2.1 + PKCE, then set `trust: untrusted` under `mcp_servers.belo` (`hermes mcp add` has no trust flag) so publish/unpublish, playbook creation, resource setup, and host-file upload go through Hermes approval:

   ```bash
   hermes mcp add belo --url https://belo.ai/mcp --auth oauth
   hermes config set mcp_servers.belo.trust untrusted
   ```

   Or add this block to `~/.hermes/config.yaml` (or your profile's `config.yaml`) and run `hermes mcp login belo`:

   ```yaml
   mcp_servers:
     belo:
       url: https://belo.ai/mcp
       auth: oauth
       trust: untrusted
   ```

3. Verify the connection:

   ```bash
   hermes mcp test belo
   ```

4. For headless servers without a local browser, open the OAuth URL on another device and paste the redirect URL back into Hermes, or create a time-limited Belo API key under **Settings → Security → API keys** (`mcp:read` and `mcp:write`), save it as `BELO_API_KEY` in your profile's secret config, and replace `auth: oauth` with `headers: { Authorization: "Bearer ${BELO_API_KEY}" }`. An API key runs analysis and chat delivery; listing, selecting, or adding workspace connections and Secrets from chat requires OAuth.

## Starter prompts

Paste any of these into Telegram, WhatsApp, or the Hermes CLI with zero database setup:

1. `What's happened to US unemployment since 2015? Chart FRED series UNRATE and send it here.`
2. `Compare US and Euro Area inflation since 2018 in Belo Lake. Send the chart and a pocket methodology PDF.`
3. `Does GDP per capita relate to life expectancy across countries in World Bank data? Send the table and a spreadsheet.`

## What arrives in chat

| Request | What Hermes sends |
|---|---|
| Default (chart, table, or app) | One phone-sized PNG card (1080 px wide, under 5 MB) with title, subtitle, verified source credit, QR code, and superscript-numbered caveats on the plate itself, paired with the bare clickable short Belo link sent as its own message (plus any overflow **Read before sharing** text when needed). |
| "Send the methodology" / "Show the code" | Pocket A5 methodology PDF with indexed steps, sources, executed SQL/R/Python code, and data samples. |
| "Send a full PDF" / "Print PDF" | Result plus methodology (for tables, page 2 includes a visual column distribution summary with histograms and statistics). Default is pocket A5; ask for print size to get regional A4 or Letter. |
| "Send the spreadsheet" | Native `.xlsx` workbook of the saved dataset. |

## Gallery

| Phone chart card (Belo Lake / FRED) | Pocket A5 methodology PDF (executed SQL & sample) |
|---|---|
| ![Phone chart card](docs/media/screenshot-chart-card.png) | ![Pocket A5 methodology PDF](docs/media/screenshot-methodology-pdf.png) |

| Phone table card | Print-ready Data Summary (page 2 of table PDFs) |
|---|---|
| ![Phone table card](docs/media/screenshot-table-card.png) | ![Data summary PDF](docs/media/screenshot-data-summary-pdf.png) |

| Multi-chart analytical app card |
|---|
| ![Belo Lake analytical app card](docs/media/screenshot-app-card.png) |

## Commands

- `/belo` or `/belo setup` — Print MCP OAuth, headless API-key, and skill setup instructions.
- `/belo prompts` — Print three zero-setup public-data prompts powered by Belo Lake.
- `hermes belo [setup|prompts|help]` — CLI equivalent of `/belo`.

## Privacy, channels, and disclosures

- **Local plugin code**: this plugin contains zero external dependencies, makes no network requests, spawns no subprocesses, reads no credentials or `.env` files, ships no telemetry, and contains no self-updater. It registers only the bundled `belo:belo` skill and the read-only `/belo` / `hermes belo` helper commands.
- **Hosted MCP service**: analysis, saved assets, and chat delivery run on Belo AI's hosted Streamable HTTP MCP server (`https://belo.ai/mcp`), which requires a Belo account and Hermes native MCP OAuth (or an explicit bearer API key in `mcp_servers.belo`). Results returned by MCP tools reach your configured LLM provider.
- **Visibility stays unchanged**: `beloDeliver` is read-only and never publishes private work. Private links ask signed-out readers to sign in. Attachments posted into a group chat are visible to members of that group.
- **WhatsApp guidance**: for business WhatsApp numbers, use the official WhatsApp Cloud API in Hermes rather than the WhatsApp Web (Baileys) bridge.
- **Sensitive data**: Belo uses your existing account and the data you have permission to access. Please do not share passwords, API keys, payment card numbers, government IDs, or health information.

## Links

- Setup & connectors guide: https://belo.ai/connectors
- Support: https://belo.ai/support
- Privacy Policy: https://belo.ai/page/legal-privacy
- Terms of Service: https://belo.ai/page/legal-terms
