import music21
import sys
from pathlib import Path

# Add scripts to path
sys.path.append('scripts')
from converter import _abc_from_notes, _valid_abc

path = "processed/musicxml/G_Minor_Bach.mxl"
score = music21.converter.parse(path)

print("Running _abc_from_notes...")
abc = _abc_from_notes(score)
if abc is None:
    print("Result is None")
else:
    print(f"Result length: {len(abc)}")
    print("First 20 lines of ABC:")
    print("\n".join(abc.splitlines()[:20]))
