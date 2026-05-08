import music21
import time
from pathlib import Path

path = "processed/musicxml/G_Minor_Bach.mxl"
score = music21.converter.parse(path)

start = time.time()
try:
    ks = score.analyze('key')
    print(f"Key analysis: {ks.tonic.name} {ks.mode}")
except Exception as e:
    print(f"Key analysis failed: {e}")
print(f"Time taken: {time.time() - start:.2f}s")
