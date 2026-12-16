import tempfile
import unittest
from pathlib import Path

from tools.repo_links import link_inventory, missing_links


class FenceTests(unittest.TestCase):
    def test_longer_matching_closer_does_not_hide_following_links(self):
        for char in ("`", "~"):
            with self.subTest(fence=char), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                doc = root / "README.md"
                (root / "existing.md").touch()
                doc.write_text(
                    f"{char * 3}markdown\n"
                    "[ignored](example.md)\n"
                    f"{char * 4}\n"
                    "[exists](existing.md) [broken](missing.md)\n",
                    encoding="utf-8",
                )
                self.assertEqual(list(missing_links([doc], root)),
                                 [(Path("README.md"), Path("missing.md"))])

    def test_shorter_or_mixed_fence_does_not_end_the_block(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            doc = root / "README.md"
            doc.write_text(
                "~~~~\n~~~\n[ignored](example.md)\n"
                "````\n[also ignored](example2.md)\n"
                "~~~~\t\n[visible](guide.md)\n",
                encoding="utf-8",
            )
            self.assertEqual(list(link_inventory([doc], root)),
                             [(Path("README.md"), Path("guide.md"))])


if __name__ == "__main__":
    unittest.main()
