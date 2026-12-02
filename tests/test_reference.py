"""Проверки справочника без сети и ключей. Запуск: python3 -m unittest discover -s tests."""
import json
from pathlib import Path
import re
import subprocess
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class ReferenceTest(unittest.TestCase):
    def test_relative_links(self):
        for page in ROOT.rglob("*.md"):
            for href in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
                target = urlsplit(href)
                if not target.scheme and target.path:
                    with self.subTest(page=page.name, href=href):
                        self.assertTrue((page.parent / unquote(target.path)).is_file())

    def test_connection_example(self):
        example = (ROOT / "checking.md").read_text(encoding="utf-8").split("```bash\n")[1].split("```")[0]
        # Подмена curl проверяет заголовок и аргументы без сетевого запроса.
        stub = 'curl() { cat; printf "%s\\n" "$@"; }\n'
        output = subprocess.run(["bash", "-c", stub + example], input="fixture-only\n",
                                text=True, check=True, capture_output=True).stdout.splitlines()
        self.assertEqual(output[0], "Authorization: Bearer fixture-only")
        self.assertFalse(any("fixture-only" in arg for arg in output[1:]))
        self.assertEqual(output[output.index("--header") + 1], "@-")
        data = json.loads(output[output.index("--data") + 1])
        self.assertEqual(data["messages"][0]["role"], "user")
        self.assertEqual(output[-1], "АДРЕС/chat/completions")
