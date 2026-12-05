# Haarvanger douchegoot

3D-printbare haarvanger (kam-inzetstuk) voor een douchegoot met U-vormig rooster en afvoerputje in het midden. Te printen op een Snapmaker 2.0.

## Maten van de goot
- Binnenbreedte 58 mm, diepte 25 mm
- Rooster 690 mm lang, afvoerputje 120 mm → ca. 285 mm vrij per kant

## Ontwerp (v2)
- Rijen stevige, taps toelopende pinnen (4 → 2,8 mm dik, 14 mm hoog) om de 33 mm
- 5 en 4 pinnen om en om per rij (9 mm hart-op-hart), zodat de rijen verspringen
- Dwarsbalkjes 1,5 mm boven de bodem, zodat het water eronderdoor loopt
- Breedte 52 mm (ruimte voor de zijkanten van het U-rooster)
- Delen van 135 mm, passen op elke Snapmaker 2.0 (A150/A250/A350)
- v1 had veel dunne pinnen (1,4–2,4 mm) en was te kwetsbaar

## Bestanden
- `stl/proefstuk_42mm.stl`: kort proefstuk om de pasvorm te testen
- `stl/haarvanger_deel_A_135mm.stl`: 2× printen
- `stl/haarvanger_deel_B_met_trekoog_135mm.stl`: 2× printen, trekoog aan de kant van het putje
- `gen.py`: genereert de STL's (parameters bovenin het bestand)

## Printinstellingen
Aanbevolen: **PETG** (vervormt niet door warm douchewater, PLA wel op den duur).

- Laagdikte 0,2 mm, 3 wanden, 100% infill, geen support
- PETG: nozzle 235 °C, bed 75 °C, snelheid ca. 40 mm/s, koelventilator 30–50%
- Retractie aan (PETG draadt makkelijk tussen de pinnetjes)
- Een dun laagje lijmstift op het bed, zodat PETG er weer af komt
- PLA kan ook: nozzle 205 °C, bed 60 °C

## STL's opnieuw genereren
```
pip install manifold3d trimesh numpy
python3 gen.py stl
```
