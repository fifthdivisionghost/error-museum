import contextlib
import io
import unittest

import museum


class MuseumTests(unittest.TestCase):
    def test_broken_code_raises_the_named_error(self):
        for exhibit in museum.EXHIBITS:
            with self.subTest(error=exhibit["error"]):
                self.assertEqual(museum.run(exhibit["broken"]), exhibit["error"])

    def test_fixed_code_runs_and_prints(self):
        for exhibit in museum.EXHIBITS:
            screen = io.StringIO()
            with self.subTest(error=exhibit["error"]), contextlib.redirect_stdout(screen):
                self.assertIsNone(museum.run(exhibit["fixed"]))
            self.assertTrue(screen.getvalue().strip())

    def test_stage(self):
        early = [e["error"] for e in museum.EXHIBITS if museum.stage(e) == "before running"]
        self.assertEqual(early, ["SyntaxError", "IndentationError"])

    def test_family(self):
        self.assertEqual(museum.family("KeyError"), ["KeyError", "LookupError", "Exception"])
        for exhibit in museum.EXHIBITS:
            self.assertEqual(museum.family(exhibit["error"])[-1], "Exception")


if __name__ == "__main__":
    unittest.main()
