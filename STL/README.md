# Druk

Nazwa pliku zawiera numer części z [rysunku montażowego](../docs/rysunek-montazowy.png) i liczbę sztuk (`x2` = dwie). Wymiary są w milimetrach.

Pliki nie były jeszcze sprawdzone w Bambu Studio ani wydrukowane. Podpory sprawdź po otwarciu w slicerze.

## Materiały

| Materiał | Części | Masa bez podpór |
|---|---|---|
| PETG-CF | wszystkie pozostałe | ok. 4060 g |
| **PETG V0** (samogasnący) | **03, 05, 31, 32**: są przy 230 V | ok. 740 g |
| PETG | 22, 23, 24, 26 oraz 29 i 30 (mleczny lub naturalny) | ok. 210 g |
| TPU | 34, 35 | ok. 40 g |

Ścianki i wypełnienie każdej części: arkusz „Części drukowane” w [BOM_skaner.xlsx](../docs/BOM_skaner.xlsx).

## Zmierz przed drukiem

| Kupiona część | Czego dotyczy |
|---|---|
| Szyba (rama ma ok. 0,5 mm luzu z każdej strony) | 14–23 |
| Sprężyny: drut 1 mm, Ø 20 mm, długość 71 mm | 01–04 |
| Siłownik z nakręconymi oczkami: 195 mm między środkami otworów | 14, 15 |
| Gniazdo IEC (otwór 47,5 × 27,5 mm) i oprawki bezpieczników (ok. 11–12 mm) | 03 |
| Telefon | 26 |

## Płyty 3MF

Katalog [plyty-3mf/](plyty-3mf) zawiera części rozłożone na stole H2S.

> **Płyty 17 i 18 mieszają zwykły PETG z PETG V0.** Nie drukuj ich w całości z jednego materiału: części 05, 31 i 32 usuń z płyty i wydrukuj osobno z PETG V0.

| Płyta | Materiał | Części |
|---|---|---|
| 01, 02 | PETG-CF | 01 i 02, po jednej na płytę |
| 03 | PETG-CF | 04 |
| 04 | PETG-CF | 08 |
| 05, 06 | PETG-CF | 09 i 10, po jednej na płytę; na płycie 05 także 06 |
| 07, 08 | PETG-CF | zaciski 18 i 19 z nakładkami 20 i 21 |
| 09, 10 | PETG-CF | po jednej 11 oraz oprawy lamp 27 i 28 |
| 11, 12 | PETG-CF | zaciski 14 i 15; na płycie 11 także 07, na płycie 12 także 33 |
| 13, 14 | PETG-CF | nakładki 16 i 17, zawiasy 12 i 13 |
| 15 | PETG-CF | 25 |
| 16 | **PETG V0** | 03 |
| 17 | **mieszane** | PETG: 22, 24, 26, 29, 30; **PETG V0: 31 (2 szt.), 32** |
| 18 | **mieszane** | PETG: 23; **PETG V0: 05** |
| 19 | TPU | 34 (12 szt.), 35 |
