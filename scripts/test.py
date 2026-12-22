"""Run from the project root after bundle install. All fixtures are temporary."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml
from PIL import Image

from artwork import COPYRIGHT, digest
from audit import audit


class SiteTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.source = self.root / "site"
        self.out = self.root / "out"
        shutil.copytree("site", self.source)
        (self.root / "scripts").mkdir()
        shutil.copy("scripts/artwork.py", self.root / "scripts")
        self.config = yaml.safe_load(Path("_config.yml").read_text())
        # Isolate the component contract from the owner's live layout and form settings.
        (self.source / "component-test.md").write_text(
            "---\ntitle: Component test\npermalink: /component-test/\ncomponents: fixture\n---\n")
        (self.source / "_data/fixture.yml").write_text(
            "- {type: form, form: test, order: 5}\n"
            "- {type: gallery, series: test, order: 10}\n")
        forms = self.source / "_data/forms.yml"
        config = yaml.safe_load(forms.read_text())
        config["test"] = dict(title="Example", endpoint="", action="Send",
                              fields=[dict(name="email", type="email", label="Email", required=True)])
        forms.write_text(yaml.safe_dump(config))

    def build(self, rejection=None):
        result = subprocess.run(["bundle", "exec", "jekyll", "build", "--config", "_config.yml", "--source", str(self.source),
                                 "--destination", str(self.out)], text=True, capture_output=True)
        log = result.stderr + result.stdout
        if rejection:
            self.assertNotEqual(result.returncode, 0, log)
            self.assertIn(rejection, log)
        else:
            self.assertEqual(result.returncode, 0, log)
            self.assertIn("Artwork check", log)
            audit(self.out, self.config["baseurl"])

    def test_initial_build(self):
        self.build()
        self.assertFalse((self.out / "artwork/example/index.html").exists())
        contact = (self.out / "component-test/index.html").read_text()
        self.assertIn("<fieldset disabled>", contact)
        self.assertNotIn("<form ", contact)
        self.assertNotIn('type="submit"', contact)
        self.assertIn("GPTBot", (self.out / "robots.txt").read_text())

    def test_configuration(self):
        forms = self.source / "_data/forms.yml"
        config = yaml.safe_load(forms.read_text())
        config["test"]["endpoint"] = "https://example.invalid/test"
        forms.write_text(yaml.safe_dump(config))
        home = self.source / "_data/fixture.yml"
        blocks = yaml.safe_load(home.read_text())
        blocks.extend([dict(type="html", body="<p>Test block</p>", order=1, rows=2),
                       dict(type="text", title="Hidden test", order=2, visible=False)])
        home.write_text(yaml.safe_dump(blocks))
        self.build()
        html = (self.out / "component-test/index.html").read_text()
        self.assertLess(html.index("Test block"), html.index("<form "))
        self.assertIn("--rows:2", html)
        self.assertNotIn("Hidden test", html)
        form = (self.out / "component-test/index.html").read_text()
        self.assertIn('action="https://example.invalid/test" method="post"', form)
        self.assertIn('type="email" required', form)
        self.assertNotIn("fieldset disabled", form)

    def test_unapproved_files(self):
        (self.source / "stray.jpg").write_bytes(b"invalid")
        self.build("Unapproved static file")

    def test_approval_gate(self):
        # Synthetic configuration exercises the validator, never a real Glaze assertion.
        limit = self.config["artwork_max_dimension"]
        raw = self.root / "test.png"
        Image.new("RGB", (limit + 100, limit + 20), "green").save(raw)
        review = self.root / "test.jpg"
        subprocess.run([sys.executable, "scripts/artwork.py", "prepare", str(raw), str(review),
                        "--owner", "Test fixture", "--watermark", "Test"], check=True)
        with Image.open(review) as image:
            self.assertEqual(max(image.size), limit)
            self.assertEqual(image.getexif()[COPYRIGHT], "Test fixture")
        path = self.source / "assets/artwork/test.jpg"
        path.parent.mkdir(exist_ok=True)
        shutil.copy(review, path)
        photo = dict(image="/assets/artwork/test.jpg", alt="Test rectangle", sha256=digest(path))
        record = dict(title="Test fixture", published=True, approved=False, images=[photo],
                      series="test", copyright="Test fixture", glaze={"confirmed": False})

        def check(rejection=None):
            (self.source / "_artwork/test.md").write_text("---\n" + yaml.safe_dump(record) + "---\nFixture")
            self.build(rejection)

        check("needs explicit publication")
        record["approved"] = True
        check("confirmation of Glaze")
        record["glaze"]["confirmed"] = True
        check()
        self.assertIn("Test rectangle", (self.out / "component-test/index.html").read_text())
        self.assertTrue((self.out / "artwork/test/index.html").is_file())
        self.assertEqual(digest(self.out / "assets/artwork/test.jpg"), photo["sha256"])
        record["copyright"] = "Wrong owner"
        check("Copyright mismatch")
        path.write_bytes(b"changed")
        check("differs from approval")
        Image.new("RGB", (limit + 1, 10)).save(path)
        photo["sha256"] = digest(path)
        check("Wrong format or size")
        record["published"] = False
        check("Unapproved static file")


if __name__ == "__main__":
    unittest.main(verbosity=2)
