from pathlib import Path

source = Path(__file__).with_name("binary67.py")
compile(source.read_bytes(), str(source), "exec")
print("Syntax test passed")
