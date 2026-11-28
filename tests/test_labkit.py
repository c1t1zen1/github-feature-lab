import unittest

from labkit import bump, slugify


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_accents_and_separator(self):
        self.assertEqual(slugify("Café Déjà Vu", sep="_"), "cafe_deja_vu")

    def test_empty(self):
        self.assertEqual(slugify("!!!"), "")


class BumpTests(unittest.TestCase):
    def test_patch_default(self):
        self.assertEqual(bump("1.2.3"), "1.2.4")

    def test_minor_resets_patch(self):
        self.assertEqual(bump("v1.2.3", "minor"), "v1.3.0")

    def test_major_drops_prerelease(self):
        self.assertEqual(bump("0.9.1-alpha.2", "major"), "1.0.0")

    def test_rejects_garbage(self):
        with self.assertRaises(ValueError):
            bump("one.two")
        with self.assertRaises(ValueError):
            bump("1.0.0", "huge")


if __name__ == "__main__":
    unittest.main()
