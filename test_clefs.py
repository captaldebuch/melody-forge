import music21
import sys
from pathlib import Path

# Add scripts to path
sys.path.append('scripts')
from converter import _abc_from_notes

# Find the mxl for bwv282
mxl_path = "processed/musicxml/bwv282.mxl"
if not Path(mxl_path).exists():
    # Try finding it in processed
    import os
    for root, dirs, files in os.walk('processed/musicxml'):
        if 'bwv282' in root or any('bwv282' in f for f in files):
             for f in files:
                 if 'bwv282' in f:
                     mxl_path = os.path.join(root, f)
                     break
        if mxl_path != "processed/musicxml/bwv282.mxl": break

print(f"Parsing {mxl_path}...")
score = music21.converter.parse(mxl_path)

print("Generating ABC...")
abc = _abc_from_notes(score)
print("Header of generated ABC:")
print("\n".join(abc.splitlines()[:15]))
