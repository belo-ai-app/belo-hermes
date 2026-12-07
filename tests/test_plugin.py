"""Tests for the Belo AI Hermes Marketplace plugin."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest

PLUGIN_DIR = Path(__file__).resolve().parent.parent


def _load_plugin():
    spec = importlib.util.spec_from_file_location(
        "belo_hermes_plugin_test",
        PLUGIN_DIR / "__init__.py",
        submodule_search_locations=[str(PLUGIN_DIR)],
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class _StubContext:
    def __init__(self):
        self.skills = {}
        self.commands = {}
        self.cli_commands = {}

    def register_skill(self, name, path, description="", frontmatter=None):
        self.skills[name] = {
            "path": Path(path),
            "description": description,
            "frontmatter": frontmatter,
        }

    def register_command(self, name, handler, description="", args_hint="", **_kwargs):
        self.commands[name] = {
            "handler": handler,
            "description": description,
            "args_hint": args_hint,
        }

    def register_cli_command(self, name, help_text, setup_fn, handler_fn=None, description=""):
        self.cli_commands[name] = {
            "help": help_text,
            "setup_fn": setup_fn,
            "handler_fn": handler_fn,
            "description": description,
        }


class TestBeloHermesPlugin(unittest.TestCase):
    def test_register_registers_skill_and_commands(self):
        plugin = _load_plugin()
        ctx = _StubContext()
        plugin.register(ctx)

        self.assertIn("belo", ctx.skills)
        self.assertTrue(ctx.skills["belo"]["path"].is_file())
        self.assertIn("belo", ctx.commands)
        self.assertIn("belo", ctx.cli_commands)

    def test_belo_command_topics(self):
        plugin = _load_plugin()
        ctx = _StubContext()
        plugin.register(ctx)
        handler = ctx.commands["belo"]["handler"]

        setup = handler("")
        self.assertIn("hermes mcp add belo --url https://belo.ai/mcp --auth oauth", setup)
        self.assertIn("https://belo.ai/mcp", setup)

        prompts = handler("prompts")
        self.assertIn("FRED series UNRATE", prompts)
        self.assertIn("Belo Lake", prompts)
        self.assertIn("World Bank", prompts)

        help_out = handler("help")
        self.assertIn("/belo setup", help_out)
        self.assertIn("/belo prompts", help_out)


if __name__ == "__main__":
    unittest.main()
