import py_compile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ScriptsCompileTest(unittest.TestCase):
    """Todo script chamado pelos workflows precisa ao menos compilar."""

    def test_all_python_files_compile(self):
        errors = []
        for path in sorted(ROOT.rglob("*.py")):
            if any(part.startswith(".") or part == "__pycache__" for part in path.parts):
                continue
            try:
                py_compile.compile(str(path), doraise=True)
            except py_compile.PyCompileError as exc:
                errors.append(f"{path.relative_to(ROOT)}: {exc.msg.strip()}")
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
