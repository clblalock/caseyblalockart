"""Run from the project root after bundle install. All fixtures are temporary."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml
from PIL import Image, PngImagePlugin

from artwork import COPYRIGHT, check_jpeg
from audit import audit
import constants


class NewArtworkTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.images = self.home / constants.PHOTO_ROOT.relative_to(Path.home())
        self.project = self.home / "website"
        self.script = self.project / "scripts/new_artwork.py"
        self.script.parent.mkdir(parents=True)
        shutil.copy("scripts/new_artwork.py", self.script)
        shutil.copy("scripts/constants.py", self.script.parent)

    def generate(self, work_id):
        return subprocess.run([sys.executable, self.script, work_id], cwd=self.home,
                              env={**os.environ, "HOME": str(self.home)},
                              capture_output=True, text=True)

    def test_create_and_resume(self):
        result = self.generate("work-002")
        self.assertEqual(result.returncode, 0, result.stderr)
        workspace = self.images / "work-002"
        for name in ("crops", "glaze-input", "glaze-output", "finished"):
            self.assertTrue((workspace / name).is_dir())
        draft = workspace / "work-002.md"
        record = yaml.safe_load(draft.read_text().split("---")[1])
        example = yaml.safe_load(Path("site/_artwork/example.md").read_text().split("---")[1])
        self.assertTrue(example.keys() <= record.keys())
        self.assertEqual(record["artwork_id"], "work-002")
        self.assertIs(record["published"], False)
        self.assertEqual(record["images"], [dict(image="/assets/artwork/work-002.jpg",
                                                 alt=None, caption=None)])
        self.assertFalse((self.project / "site").exists())

        draft.write_text("My edits")
        (workspace / "finished").rmdir()
        result = self.generate("work-002")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(draft.read_text(), "My edits")
        self.assertTrue((workspace / "finished").is_dir())

    def test_reject_paths(self):
        self.assertNotEqual(self.generate("../outside").returncode, 0)
        self.assertFalse(self.images.exists())
        self.assertFalse((self.project / "site").exists())

    def test_existing_draft_directory(self):
        folder = self.images / "work-003/work-003.md"
        folder.mkdir(parents=True)
        result = self.generate("work-003")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("folder occupies the draft path", result.stderr)
        self.assertTrue(folder.is_dir())


class ArgumentTests(unittest.TestCase):
    def test_audit_directory(self):
        self.assertEqual(constants.parse_audit_args([]).directory, Path("_site"))
        self.assertEqual(constants.parse_audit_args(["preview"]).directory, Path("preview"))


class PhotoTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.source = self.root / "gimp.png"
        metadata = PngImagePlugin.PngInfo()
        metadata.add_text("Comment", "private")
        Image.new("RGB", (2800, 2100), "green").save(self.source, pnginfo=metadata)

    def run_tool(self, *args, rejection=None):
        result = subprocess.run([sys.executable, "scripts/artwork.py", *args],
                                text=True, capture_output=True)
        if rejection:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(rejection, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_photo_presets(self):
        original = self.source.read_bytes()
        limit = yaml.safe_load(Path("_config.yml").read_text())["artwork_max_dimension"]
        for target, width in (("website", limit), ("thumbnail", 320), ("etsy", 2700),
                              ("bigcartel", 1000), ("shopify", 2048)):
            png = self.root / f"{target}.png"
            jpg = self.root / f"{target}.jpg"
            self.run_tool("glaze-input", self.source, png, "--target", target, "--watermark", "Test")
            with Image.open(png) as image:
                self.assertEqual(image.size, (width, round(width * 0.75)))
                self.assertEqual(image.info, {})
                self.assertGreater(image.getextrema()[0][1], 0)  # Watermark on solid green
            self.run_tool("prepare", png, jpg, "--target", target, "--owner", "Test")
            check_jpeg(jpg, width)
            with Image.open(jpg) as image:
                self.assertEqual(image.width, width)
                self.assertEqual(image.getexif()[COPYRIGHT], "Test")
        self.assertEqual(self.source.read_bytes(), original)

    def test_direct_export(self):
        for target in ("website", "thumbnail", "etsy", "bigcartel", "shopify"):
            args = [] if target == "website" else ["--target", target]
            self.run_tool("prepare", self.source, *args)
            jpg = self.root / f"gimp-{target}.jpg"
            with Image.open(jpg) as image:
                self.assertEqual(image.format, "JPEG")
                if target == "thumbnail":
                    self.assertEqual(image.size, (320, 240))
                self.assertEqual(dict(image.getexif()), {})
                self.assertNotIn("comment", image.info)
            self.run_tool("prepare", self.source, *args, rejection="File exists")

    def test_shared_square_crop(self):
        source = self.root / "square.png"
        Image.new("RGB", (2200, 2200), "green").save(source)
        for target, side in (("thumbnail", 320), ("bigcartel", 1000), ("shopify", 2048)):
            self.run_tool("prepare", source, "--target", target)
            self.run_tool("glaze-input", source, "--target", target)
            for suffix in (".jpg", "-glaze-input.png"):
                with Image.open(self.root / f"square-{target}{suffix}") as image:
                    self.assertEqual(image.size, (side, side))

    def test_optional_watermark(self):
        png = self.root / "plain.png"
        self.run_tool("glaze-input", self.source, png)
        with Image.open(png) as image:
            self.assertEqual(image.getextrema()[0], (0, 0))
        self.run_tool("prepare", self.source, "--watermark", "Test")
        with Image.open(self.root / "gimp-website.jpg") as image:
            self.assertGreater(image.getextrema()[0][1], 100)

    def test_smaller_inputs_and_safeguards(self):
        small = self.root / "small.png"
        args = ("glaze-input", self.source, small, "--watermark", "Test")
        self.run_tool(*args, "--max-side", "800")
        with Image.open(small) as image:
            self.assertEqual(image.size, (800, 600))
        self.run_tool(*args, rejection="File exists")
        self.run_tool(*args, "--max-side", "0", rejection="Choose --max-side")
        self.run_tool("glaze-input", self.source, "inside.png", "--watermark", "Test",
                      rejection="outside this repository")
        jpg = self.root / "small.jpg"
        log = self.run_tool("prepare", small, jpg, "--owner", "Test", "--target", "etsy")
        self.assertIn("Below Etsy", log)
        with Image.open(jpg) as image:
            self.assertEqual(image.size, (800, 600))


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
        shutil.copy("scripts/constants.py", self.root / "scripts")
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

    def test_unexpected_files(self):
        (self.source / "stray.jpg").write_bytes(b"invalid")
        self.build("Unexpected static file")

    def test_gallery_with_plain_jpeg(self):
        limit = self.config["artwork_max_dimension"]
        raw = self.root / "test.png"
        Image.new("RGB", (limit + 100, limit + 20), "green").save(raw)
        subprocess.run([sys.executable, "scripts/artwork.py", "prepare", str(raw)], check=True)
        path = self.source / "assets/artwork/test.jpg"
        path.parent.mkdir(exist_ok=True)
        shutil.copy(self.root / "test-website.jpg", path)
        photo = dict(image="/assets/artwork/test.jpg", alt="Test rectangle")
        record = dict(title="Test fixture", images=[photo], series="test")

        def check(rejection=None):
            (self.source / "_artwork/test.md").write_text("---\n" + yaml.safe_dump(record) + "---\nFixture")
            self.build(rejection)

        check()
        self.assertIn("Test rectangle", (self.out / "component-test/index.html").read_text())
        page = self.out / "artwork/test/index.html"
        self.assertNotIn("<figcaption>", page.read_text())
        self.assertEqual((self.out / "assets/artwork/test.jpg").read_bytes(), path.read_bytes())

        # A replacement from another editor works without changing the record.
        Image.new("RGB", (200, 100), "blue").save(path)
        check()
        record["copyright"] = "Test credit"
        check()
        self.assertIn("© Test credit", page.read_text())
        photo["alt"] = ""
        check("Missing alt text")
        photo["alt"] = "Test rectangle"
        Image.new("RGB", (limit + 1, 10)).save(path)
        check("Wrong format or size")
        Image.new("RGB", (200, 100)).save(path, comment=b"private")
        check("Unexpected image metadata")
        record["published"] = False
        check("Unexpected static file")
        path.unlink()
        check()
        self.assertFalse(page.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
