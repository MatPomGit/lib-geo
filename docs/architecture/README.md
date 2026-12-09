# Architektura biblioteki

[ARCHITECTURE.md](../../ARCHITECTURE.md) jest krótkim przeglądem systemu. Szczegóły przechowuj wyłącznie tutaj, nie powielając kontraktów `config/api.json`.

- [Komponenty](components.md): rzeczywiste moduły, granice i API.
- [Przepływy](data-flow.md): wejścia, serializacja, wyjścia i uprawnienia.
- [Dystrybucja](distribution.md): build, pakiet, instalacja i wydanie.
- [ADR](../adr/README.md): uzasadnienia istotnych decyzji.
- [Model zagrożeń](../security/threat-model.md): ryzyka i dowody kontroli.

**Stan: NOT_IMPLEMENTED.** Wraz z pierwszym działającym modułem podaj rzeczywistą ścieżkę kodu, kontrakt, test i wspierane środowisko. Nie opisuj planu jako zweryfikowanej implementacji.

## MVP

Kod wykonawczy: [src/lib_geo](../../src/lib_geo). Przenosi punkt XY z istniejącego lokalnego układu kartezjańskiego do drugiego układu. Jeden krok obrotu (radiany przeciwnie do ruchu wskazówek zegara) i przesunięcia (te same jednostki co punkt), z nazwanymi układami i operacją odwrotną. Poza zakresem są geodezyjne układy odniesienia, SE(3), kalibracja i TF2.
