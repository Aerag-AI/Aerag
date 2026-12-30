"""Check portable skills and the legacy marketplace pointer without a network."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"aerag", "aerag-setup", "agentboard", "orchestrator"}


class Skills(unittest.TestCase):
    def test_portable(self):
        files = {path.parent.name: path for path in (ROOT / 'skills').glob('*/SKILL.md')}
        self.assertEqual(set(files), SKILLS)
        for name, path in files.items():
            body = path.read_text(encoding="utf-8")
            self.assertTrue(body.startswith(f"---\nname: {name}\ndescription:"))
            meta = (path.parent / "agents/openai.yaml").read_text(encoding="utf-8")
            self.assertIn("$" + name, meta)
            self.assertNotIn("$aerag:", meta)
            self.assertNotIn("Sonnet", body)
            for link in re.findall(r"\]\(([^)]+)\)", body):
                if not link.startswith("https://"):
                    target = (path.parent / link).resolve()
                    self.assertIn(path.parent, target.parents)
                    self.assertTrue(target.is_file())

    def test_safety_and_fallbacks(self):
        def read(name):
            return (ROOT / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8')
        for term in ('capture_turn', 'capture_decide', 'Schweigen', 'ChatGPT', 'remember'):
            self.assertIn(term, read('aerag'))
        for term in ('Lebenszeichen', 'agentboard_liste', 'agentboard_uebernehmen', 'Herkunft:'):
            self.assertIn(term, read('agentboard'))
        self.assertIn("keine parallelen Karten", read("orchestrator"))
        self.assertIn("Leseprüfung", read("aerag-setup"))

    def test_marketplace_only_forwards(self):
        entry, = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())["plugins"]
        source = entry["source"]
        self.assertEqual(source["source"], "git-subdir")
        self.assertEqual(source["url"], "https://github.com/Aerag-AI/aerag-plugin.git")
        self.assertEqual(source["path"], "./plugins/aerag")
        self.assertEqual([p for p in (ROOT / "plugins/aerag").rglob("*") if p.is_file()], [])
