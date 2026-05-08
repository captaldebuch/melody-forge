import music21
from pathlib import Path

path = "processed/musicxml/Bach_Toccata_and_Fugue_in_D_Minor_Piano_solo.mxl"
score = music21.converter.parse(path)

for i, part in enumerate(score.parts):
    voices = part.flatten().getElementsByClass('Voice')
    print(f"Part {i+1} has {len(voices)} voices (via flatten)")
    
    # Check if there are overlapping notes
    notes = list(part.flatten().notes)
    total_duration = sum(n.duration.quarterLength for n in notes)
    measures = list(part.getElementsByClass('Measure'))
    expected_duration = len(measures) * 4.0 # assuming 4/4
    print(f"Part {i+1}: Total notes duration {total_duration}, Expected {expected_duration}")
