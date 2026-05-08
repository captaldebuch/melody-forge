import music21
path = "processed/musicxml/tune_006795.xml" # Wait, is it .xml or .mxl?
# Let me check the actual extension
import os
for ext in ['.xml', '.mxl']:
    if os.path.exists(f"processed/musicxml/tune_006795{ext}"):
        path = f"processed/musicxml/tune_006795{ext}"
        break

score = music21.converter.parse(path)
print(f"Measures: {len(score.parts[0].getElementsByClass('Measure'))}")
