import unittest
from contextlib import redirect_stdout
from io import StringIO

from app.hello import hello
from app.main import main


class HelloTestCase(unittest.TestCase):
    def test_hello(self) -> None:
        self.assertIn("Hello", hello())

    def test_main(self) -> None:
        out = StringIO()
        with redirect_stdout(out):
            main()
        self.assertIn("Hello", out.getvalue())
