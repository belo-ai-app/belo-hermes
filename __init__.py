"""Belo AI plugin entrypoint for Hermes Agent.

Registers the bundled ``belo`` workflow skill (loaded as ``belo:belo``) plus a
read-only ``/belo`` slash command and ``hermes belo`` CLI helper that print
exact connection, skill, and starter-prompt instructions for Belo AI's hosted
Streamable HTTP MCP server at ``https://belo.ai/mcp``.

Zero external dependencies, no network calls, no subprocesses, no credential
reads, and no mutations to user configuration.
"""

from __future__ import annotations

from pathlib import Path

_PLUGIN_ROOT = Path(__file__).resolve().parent
_SKILL_MD = _PLUGIN_ROOT / "skills" / "belo" / "SKILL.md"

_SETUP_TEXT = """Belo AI for Hermes Agent
Data analysis you can verify — powered by Belo Lake and your connected sources.

1. Connect the hosted Belo MCP server (OAuth 2.1 + PKCE), then add `trust: untrusted` under `mcp_servers.belo` (`hermes mcp add` has no trust flag) so publish/unpublish, playbook creation, resource setup, and host-file upload go through Hermes approval:
   hermes mcp add belo --url https://belo.ai/mcp --auth oauth
   hermes config set mcp_servers.belo.trust untrusted

   Or add to config.yaml and sign in with `hermes mcp login belo`:
     mcp_servers:
       belo:
         url: https://belo.ai/mcp
         auth: oauth
         trust: untrusted

2. Verify tools are live:
   hermes mcp test belo

3. Bundled skill registered by this plugin:
   belo:belo (or install the standalone skill via:
     hermes skills install https://belo.ai/.well-known/skills/belo/SKILL.md)

4. Instant access to Belo Lake (zero database setup):
   Official statistics from FRED, Eurostat, OECD, ECB, BIS, the World Bank,
   Google Data Commons, IBGE, and Banco Central do Brasil — plus your own
   CSV/Excel/Parquet files and PostgreSQL, MySQL, SQL Server, BigQuery,
   Oracle, or ClickHouse databases.

Headless host option:
   Create a time-limited Belo API key (Settings -> Security -> API keys) with
   mcp:read and mcp:write, store it in your profile's secret config, and send
   Authorization: Bearer ${BELO_API_KEY}. Note that listing, selecting, or
   creating workspace connections and Secrets from chat requires OAuth.

Docs: https://belo.ai/connectors
"""

_PROMPTS_TEXT = """Starter prompts (public Belo Lake datasets, zero database setup):

1. What's happened to US unemployment since 2015? Chart FRED series UNRATE and send it here.
2. Compare US and Euro Area inflation since 2018 in Belo Lake. Send the chart and a pocket methodology PDF.
3. Does GDP per capita relate to life expectancy across countries in World Bank data? Send the table and a spreadsheet.

Docs: https://belo.ai/connectors
"""

_HELP_TEXT = """Belo AI commands:
  /belo          Show connection and setup steps
  /belo setup    Show MCP OAuth and headless API-key setup steps
  /belo prompts  Show three zero-setup public-data starter prompts

Docs: https://belo.ai/connectors
"""


def _format_belo_command(raw_args: str = "") -> str:
    topic = (raw_args or "").strip().lower()
    if topic in ("", "setup", "status", "connect"):
        return _SETUP_TEXT.strip()
    if topic in ("prompts", "examples", "try"):
        return _PROMPTS_TEXT.strip()
    return _HELP_TEXT.strip()


def _setup_cli_subparser(subparser) -> None:
    subparser.add_argument(
        "topic",
        nargs="?",
        default="setup",
        choices=("setup", "prompts", "help"),
        help="Topic to display (default: setup).",
    )


def _handle_cli_command(args) -> int:
    topic = getattr(args, "topic", "setup")
    print(_format_belo_command(topic))
    return 0


def register(ctx) -> None:
    if _SKILL_MD.is_file():
        ctx.register_skill(
            "belo",
            _SKILL_MD,
            description=(
                "Analyze public or connected data in Belo AI and deliver "
                "phone-sized chart, table, or app images and pocket A5 "
                "methodology PDFs in Telegram or WhatsApp."
            ),
        )

    ctx.register_command(
        "belo",
        _format_belo_command,
        description="Show Belo AI MCP setup steps and starter prompts.",
        args_hint="[setup|prompts|help]",
    )

    ctx.register_cli_command(
        "belo",
        "Show Belo AI MCP setup steps and starter prompts",
        _setup_cli_subparser,
        _handle_cli_command,
        description="Print connection steps and starter prompts for Belo AI.",
    )
