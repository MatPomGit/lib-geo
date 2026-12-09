# lib-geo

**Wersja źródła:** 1.0.0 · **Stan:** MVP biblioteki w rozwoju, bez wydania.

## Transformacja punktów między układami

Przenosi punkt XY z istniejącego lokalnego układu kartezjańskiego do drugiego układu. Jeden krok obrotu (radiany przeciwnie do ruchu wskazówek zegara) i przesunięcia (te same jednostki co punkt), z nazwanymi układami i operacją odwrotną. Poza zakresem są geodezyjne układy odniesienia, SE(3), kalibracja i TF2.

Python 3.11 lub nowszy. Brak zależności wykonawczych. Z katalogu repozytorium wykonaj `python -m pip install .`.

```python
from lib_geo import Transform2D

print(Transform2D("sensor", "rig", 0, 10, 20).apply((2, 3), source="sensor"))
```

Test: `python -m unittest discover -s tests -v`. Kontrakt: [config/api.json](config/api.json). Odbiorcy i dalsze kroki: [ROADMAP.md](ROADMAP.md). Przykład jest syntetyczny; integracja z rzeczywistym odbiorcą pozostaje odrębnym etapem.

Autor: Mateusz Pomianek. Licencja: [Apache-2.0](LICENSE).
