# Stabilność API, interfejsy i migracje

Zdefiniuj publiczny API, nazwy symboli, typy, wyjątki, jednostki, semantykę wejść/wyjść i wersję schematu.
Dla semantycznie niezgodnej zmiany: nowy MAJOR, udokumentowana migracja i testy kompatybilności odbiorców.
`config/api.json` jest rejestrem planu; nie oznacza, że biblioteka udostępnia już API.

## API 1.0.0

Przenosi punkt XY z istniejącego lokalnego układu kartezjańskiego do drugiego układu. Jeden krok obrotu (radiany przeciwnie do ruchu wskazówek zegara) i przesunięcia (te same jednostki co punkt), z nazwanymi układami i operacją odwrotną. Poza zakresem są geodezyjne układy odniesienia, SE(3), kalibracja i TF2. Zobacz przykład w [README](../README.md).
