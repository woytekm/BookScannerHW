# BookScannerHW

Skaner do książek do samodzielnego zbudowania: otwarta książka do 2×A4 leży na sprężynującym stole, dociska ją szyba, a zdjęcie robi z góry telefon. Większość części jest drukowana w 3D.

![Rysunek montażowy](docs/rysunek-montazowy.png)

> **Status: projekt, jeszcze niezbudowany.** Skaner nie był wydrukowany ani złożony, a płytki nie były zamówione ani uruchomione. Wymiary i obciążenia pochodzą z modelu. Po ostatnich poprawkach (uziemienie, kanał przewodu lampy) nie powtórzono pełnego przeglądu bezpieczeństwa.

## Uwaga

- **230 V w podstawie.** Połączenia sieciowe i uziemienie powinna wykonać lub sprawdzić osoba z uprawnieniami elektrycznymi, zanim włączysz prąd.
- **Szyba waży ok. 4,8 kg i jest podnoszona.** Przed pierwszym otwarciem przykręć skaner do blatu. Nie wkładaj rąk pod szybę, dopóki nie widzisz, że hak trzyma.

## Co jest w repo

| Katalog | Zawartość |
|---|---|
| [STL/](STL) | 35 części do druku oraz 19 gotowych płyt 3MF na Bambu Lab H2S |
| [PCB/](PCB) | dwie płytki (lampa LED, ładowanie telefonu): KiCad, gerbery, BOM, [opis elektroniki](PCB/README.md) |
| [docs/](docs) | [instrukcja montażu](docs/montaz.md), [pełny BOM](docs/BOM_skaner.xlsx), rysunki, schematy |
| [CAD/](CAD) | [pliki źródłowe modelu](CAD/README.md) |

## Główne elementy

- Szyba hartowana 600 × 400 × 8 mm na zawiasach, z dwoma siłownikami gazowymi UNIS003
- Dwie płyty stołu na 8 sprężynach
- Dwa profile aluminiowe 3030: 664 mm i 547 mm
- Dwie lampy po 16 diod LED 2835, zasilacz MeanWell LRS-50-5
- Telefon z Androidem; wkładka jest zaprojektowana pod Redmi Note 10 Pro

## Od czego zacząć

1. Kup części z [BOM-u](docs/BOM_skaner.xlsx).
2. **Zmierz kupione części, zanim zaczniesz drukować** ([lista](STL/README.md#zmierz-przed-drukiem)).
3. Wydrukuj części według [STL/README.md](STL/README.md).
4. Zamów i polutuj płytki według [PCB/README.md](PCB/README.md).
5. Złóż całość według [instrukcji montażu](docs/montaz.md).

## Licencja

Copyright © 2026 woytekm

Projekt jest udostępniony na licencji [CERN-OHL-S v2](LICENSE) (SPDX: `CERN-OHL-S-2.0`). Możesz go budować, zmieniać i rozpowszechniać, także komercyjnie. Jeśli przekazujesz innym zmienioną wersję albo zbudowany skaner, musisz udostępnić jego pliki źródłowe na tej samej licencji. Wiążący jest tekst w pliku LICENSE.

Projekt jest udostępniony bez żadnej gwarancji, w tym bez gwarancji przydatności do określonego celu.

Źródło: https://github.com/woytekm/BookScannerHW
