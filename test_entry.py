import pathlib
import subprocess
import sys
import tempfile


def run_entry():
    with tempfile.TemporaryDirectory() as folder:
        out = pathlib.Path(folder) / "entry.txt"
        subprocess.run([sys.executable, "-P", "-s", "main.py", str(out)], check=True)
        return out.read_text(encoding="utf-8")


def test_entry():
    text = run_entry()
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    for needle in ("FACE Mara Venn", "STYLE+LIGHT", "TEMPLATE", "{pose=", "{wardrobe=",
                   "{camera=", "{scene=", "SCENES", "NEG:", "CHECK", "5200K",
                   "mole under left eye", "1 eye-width apart", "Swap FACE"):
        assert needle in text, needle
    print(f"OK {len(text)} chars")


if __name__ == "__main__":
    test_entry()
