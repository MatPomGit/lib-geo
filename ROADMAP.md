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

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P1 (kolejny etap po P0)
**Szacunek:** 3–4 PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

### Punkt wyjścia

Szkielet z ogólnym `ROADMAP.md`, bez kodu domenowego. Issue #1 definiuje pozy i transformacje 2D/3D.

Wersja źródłowa zapisana w metadanych: `0.1.0`.

Źródła: [main ab25c4ec41](https://github.com/MatPomGit/lib-geo/commit/ab25c4ec414277b5163321f0090929904f050048) · [README](https://github.com/MatPomGit/lib-geo/blob/ab25c4ec414277b5163321f0090929904f050048/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-geo/blob/ab25c4ec414277b5163321f0090929904f050048/PROJECT_STATE.yaml) · [Issue #1](https://github.com/MatPomGit/lib-geo/issues/1).

### Kolejność realizacji

1. **Pierwsze zadanie.** Doprecyzować M0/M1 w istniejącej roadmapie. Zdefiniować jawne `source_frame` i `target_frame`, jednostki SI, kolejność kwaternionu, format JSON i kierunek kompozycji.
2. **Weryfikacja.** Zaimplementować minimalne SE(2)/SE(3): transformację punktu, kompozycję i odwrotność. Sprawdzić tożsamość, znane obroty, błędne ramy i odrzucanie zerowych kwaternionów.
3. **Odbiór i dalszy zakres.** Odebrać jeden wymienny zestaw wektorów testowych w konsumentach. Bez dublowania modelu kamer `lib-vis`, śledzenia `lib-track` ani fizyki.

### Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.
