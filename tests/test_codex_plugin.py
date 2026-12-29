"""Offline checks for the GitHub marketplace. No account or running MCP server needed."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
import os


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "plugins/aerag"
ENDPOINT = "https://mcp.aerag.ai/mcp/code"
SKILLS = {"aerag", "agentboard", "orchestrator", "aerag-setup"}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


class PluginTests(unittest.TestCase):
    def test_marketplace(self):
        catalog = read(ROOT / ".agents/plugins/marketplace.json")
        self.assertEqual(catalog["name"], "aerag-ai")
        entry, = catalog["plugins"]
        self.assertEqual(entry["source"], {"source": "local", "path": "./plugins/aerag"})
        self.assertEqual(entry["policy"], {"installation": "AVAILABLE", "authentication": "ON_INSTALL"})
        plugin = read(PACKAGE / "plugin.json")
        self.assertEqual(plugin["name"], entry["name"])
        self.assertEqual(plugin["name"], "aerag")
        self.assertRegex(plugin["version"], r"^\d+\.\d+\.\d+$")
        extension = plugin["extensions"]["com.openai"]
        self.assertEqual(extension["onboardingSkill"], "./skills/aerag-setup/SKILL.md")
        self.assertEqual(extension["hooks"], "./hooks/hooks.json")
        self.assertEqual(read(PACKAGE / "mcp.json")["mcpServers"], {
            "aerag": {"url": ENDPOINT, "type": "streamable-http"}
        })

    def test_skills(self):
        paths = {p.parent.name: p for p in (PACKAGE / "skills").glob("*/SKILL.md")}
        self.assertEqual(paths.keys(), SKILLS)
        for name, path in paths.items():
            body = path.read_text(encoding="utf-8")
            self.assertTrue(body.startswith(f"---\nname: {name}\ndescription:"))
            meta = (path.parent / "agents/openai.yaml").read_text(encoding="utf-8")
            self.assertIn(f"$aerag:{name}", meta)
            implicit = "false" if name == "aerag-setup" else "true"
            self.assertIn(f"allow_implicit_invocation: {implicit}", meta)
            for link in re.findall(r"\]\(([^)]+)\)", body):
                if not link.startswith("https://"):
                    target = (path.parent / link).resolve()
                    self.assertIn(PACKAGE, target.parents)
                    self.assertTrue(target.is_file(), link)
        orchestrator = paths["orchestrator"].read_text(encoding="utf-8")
        request = json.loads(orchestrator.split("```json\n", 1)[1].split("```", 1)[0])
        self.assertEqual(request["model"], "gpt-6.3-astra")
        self.assertEqual(request["reasoning_effort"], "high")
        self.assertEqual(request["fork_turns"], "none")
        board = paths["agentboard"].read_text(encoding="utf-8")
        for action in ("liste", "merken", "uebernehmen", "lebenszeichen", "aendern", "erledigt", "an_mensch"):
            self.assertIn("agentboard_" + action, board)
        self.assertIn("Herkunft: <Sitzung>, gefunden bei <Anlass>", board)

    def test_session_hint_is_static(self):
        events = read(PACKAGE / "hooks/hooks.json")["hooks"]
        self.assertEqual(list(events), ["SessionStart"])
        group, = events["SessionStart"]
        hook, = group["hooks"]
        self.assertEqual(set(hook), {"type", "command", "timeout"})
        self.assertEqual(hook["type"], "command")
        # No shell expansion, redirection, user input, files, scripts or network commands.
        command = hook["command"]
        self.assertRegex(command, r'^echo "[A-Za-z0-9_ ,:.-]+"$')
        for name in SKILLS - {"aerag-setup"}:
            self.assertIn("aerag:" + name, command)
        self.assertIn("search_memory", command)
        shell = (["powershell.exe", "-NoProfile", "-NonInteractive", "-Command"]
                 if os.name == "nt" else ["/bin/sh", "-c"])
        out = subprocess.check_output(shell + [command], input=b"ignored input", timeout=10)
        self.assertEqual(out.decode("ascii").strip(), command[6:-1])

    @unittest.skipUnless(shutil.which("codex"), "Codex CLI required for installation test")
    def test_clean_install(self):
        with tempfile.TemporaryDirectory() as home:
            def cli(*args):
                result = subprocess.run(
                    [shutil.which("codex"), *args, "--json"],
                    cwd=home, env={**os.environ, "CODEX_HOME": home},
                    stdin=subprocess.DEVNULL, capture_output=True, timeout=60, check=True,
                )
                return json.loads(result.stdout)

            cli("plugin", "marketplace", "add", str(ROOT))
            installed = cli("plugin", "add", "aerag@aerag-ai")
            self.assertEqual(installed["pluginId"], "aerag@aerag-ai")
            cached = Path(installed["installedPath"]).resolve()
            self.assertIn(Path(home).resolve(), cached.parents)
            for source in PACKAGE.rglob("*"):
                if source.is_file():
                    self.assertEqual((cached / source.relative_to(PACKAGE)).read_bytes(), source.read_bytes())
            server = cli("mcp", "get", "aerag")
            self.assertTrue(server["enabled"])
            self.assertEqual(server["transport"]["url"], ENDPOINT)


if __name__ == "__main__":
    unittest.main()
