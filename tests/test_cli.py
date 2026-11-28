import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from labkit.__main__ import main


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = main(list(argv))
    return code, out.getvalue().strip(), err.getvalue().strip()


class CliTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(run("slugify", "GitHub", "Feature", "Lab!"), (0, "github-feature-lab", ""))

    def test_bump_minor(self):
        self.assertEqual(run("bump", "v1.0.0", "minor")[:2], (0, "v1.1.0"))

    def test_bad_version_exit_code(self):
        code, _, err = run("bump", "nope")
        self.assertEqual(code, 2)
        self.assertIn("not a semantic version", err)
