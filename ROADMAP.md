# ROADMAP

Zakres: pierwsze stabilne wydanie. Zadania i błędy: GitHub Issues; grupy wydań: Milestones. Nie twórz BACKLOG.md ani TODO.md. SemVer jest niezależny od dojrzałości.

Zaznacz `[x]` wyłącznie po potwierdzeniu kryterium, dodając na końcu ` | evidence: https://github.com/OWNER/REPO/pull/123` (również issue, commit lub actions/runs). Dowód musi potwierdzać kryterium; sam link nie jest dowodem. Cofnij zaznaczenie, jeśli dowód utracił ważność. Szablon nie jest dowodem działania pakietu.

`python scripts/roadmap_progress.py` oblicza postęp jako udział spełnionych kryteriów oraz najwyższy kolejny w pełni ukończony etap od M0. Jest to miara realizacji kryteriów, nie nakładu pracy ani jakości. M8 oznacza utrzymanie po M7; dalsze wydania planuj w Issues/Milestones.

## M0 Koncepcja

- [ ] M0.1 Uzgodniono cel, odbiorców i zakres
- [ ] M0.2 Uzgodniono kryteria akceptacji MVP

## M1 Architektura

- [ ] M1.1 Walidacja struktury przechodzi
- [ ] M1.2 Uzgodniono rzeczywiste interfejsy i zależności

## M2 MVP

- [ ] M2.1 Działa minimalny przepływ użytkownika
- [ ] M2.2 Test dymny rzeczywistego MVP przechodzi

## M3 Implementacja

- [ ] M3.1 Zaimplementowano funkcje zakresu wydania
- [ ] M3.2 Testy jednostkowe i przypadki brzegowe przechodzą

## M4 Walidacja

- [ ] M4.1 Testy integracyjne i regresyjne na platformach docelowych przechodzą
- [ ] M4.2 Zweryfikowano bezpieczeństwo, licencje i zależności

## M5 Użyteczność

- [ ] M5.1 Instalacja i przykład działają w czystym środowisku
- [ ] M5.2 Dokumentacja odpowiada rzeczywistemu API lub interfejsowi

## M6 Stabilizacja

- [ ] M6.1 Zweryfikowano kontrakt, SemVer i migracje
- [ ] M6.2 Bramki wydania oraz niezależny review zakończone

## M7 Wydanie stabilne

- [ ] M7.1 Autoryzowane stabilne wydanie z identyfikowalnym artefaktem jest dostępne
- [ ] M7.2 Instalacja wydanego artefaktu i test odbiorcy przechodzą

## Najbliższe pakiety prac

**Wersja planu:** 1.1.0 · **Data:** 2026-12-03 · **Priorytet:** P2 (po konkretnym odbiorcy transformacji)

### Stan i dowody

Zgodność z RGBT/RVI/XR jest hipotezą. Nie wykazano, że nowy pakiet jest twardą zależnością którejkolwiek sprawdzonej aplikacji.

### Następny pakiet prac

Rozpocząć od jednego wektora testowego i istniejącej transformacji. Pełne SE(2)/SE(3) dopiero po potwierdzeniu potrzeby. Nie dublować TF2 ani modelu kamery.

### Kryterium odbioru

Zapisać dokładne rewizje, polecenie i zakres faktycznie wykonanego testu. Walidacja sprzętu, zgoda na badanie i wydanie pozostają odrębnymi bramkami, jeśli dotyczą zadania.

## Pierwszy przepływ w kodzie

Przenosi punkt XY z istniejącego lokalnego układu kartezjańskiego do drugiego układu. Jeden krok obrotu (radiany przeciwnie do ruchu wskazówek zegara) i przesunięcia (te same jednostki co punkt), z nazwanymi układami i operacją odwrotną. Poza zakresem są geodezyjne układy odniesienia, SE(3), kalibracja i TF2. Szczegóły uruchomienia: [README.md](README.md). Wpięcie do odbiorcy pozostaje oddzielnym krokiem.
