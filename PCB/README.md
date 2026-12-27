# Skaner do książek: oświetlenie LED i zasilanie telefonu (v0.2)

Wstępna wersja. Trzy części:

| Blok | Gdzie | Co robi |
|---|---|---|
| Skrzynka zasilacza | w podstawie skanera | 230 V → 5 V (MeanWell LRS-50-5) |
| Płytka **lampa_led** ×2 | w oprawach lamp, po bokach | 16 białych LED 2835 na płytce |
| Płytka **usb_telefon** | w kieszeni na końcu wysięgnika | gniazdo USB-A do ładowania telefonu |

Schematy: [schemat_1_zasilacz.png](../docs/schematy/schemat_1_zasilacz.png), [schemat_2_lampa.png](../docs/schematy/schemat_2_lampa.png), [schemat_3_usb.png](../docs/schematy/schemat_3_usb.png). Lista części: [BOM.csv](BOM.csv), osobno dla płytek: [lampa_led](lampa_led/BOM_lampa_led.csv), [usb_telefon](usb_telefon/BOM_usb_telefon.csv).

## Założenia

- **Każda dioda ma swój rezystor 33 Ω prosto z 5 V.** To najprostszy układ do ręcznego lutowania: nie ma przetwornicy ani sterownika. Prąd diody ≈ (5 − 2,9) / 33 ≈ 64 mA. Rozrzut napięcia diod (2,8–3,0 V) daje około ±5 % różnicy jasności, czego na skanie nie widać.
- **Prąd stały, bez PWM.** Dzięki temu na zdjęciach z telefonu nie pojawi się migotanie ani prążki.
- **Moc:** każda płytka bierze ok. 1,05 A, czyli 5,2 W, z czego ok. 2,2 W to straty na rezystorach. Razem z telefonem (do ~1,5 A) wychodzi ok. 3,6 A, więc zasilacz 10 A ma duży zapas.
- **Bezpieczniki przy zasilaczu:** po jednym w przewodzie +5 V każdej gałęzi, tuż przy zacisku +V: 2 A na każdą lampę i 3 A na USB (samochodowe płytkowe w oprawkach na przewód). Mają chronić przewody na całej długości. Zasilacz sam ogranicza prąd dopiero przy ~11–14 A.
- **Bezpieczniki PTC na płytkach:** po 2 A na lampach i na USB. Wersja 1,5 A trzyma w 60 °C tylko 1,02 A, a lampa bierze ok. 1,05 A (opis na płytce może jeszcze mówić 1,5 A). Chronią tylko to, co jest za nimi: płytkę oraz kabel do telefonu. Przewodu między zasilaczem a płytką nie chronią (w v0.1 było to opisane błędnie).
- **USB:** D+ jest zwarte z D−. Telefon traktuje wtedy gniazdo jak zwykłą ładowarkę i bierze do ~1,5 A.
- **Przewody:** z zacisków zasilacza wychodzą 3 osobne przewody 2×0,75 mm², po jednym do każdej płytki, każdy z własnym bezpiecznikiem. Spadek napięcia na 1,5 m to ok. 0,05–0,1 V, więc nie ma znaczenia.

## Płytki

| | lampa_led | usb_telefon |
|---|---|---|
| Wymiar | 180 × 48 mm, 4 otwory M3 | 18 × 34 mm |
| Warstwy | 2: góra +5V, dół GND jako radiator | 2 |
| Elementy | LED i rezystory na górze, złącze śrubowe od spodu | wszystko na górze |
| DRC KiCad | 0 błędów | 0 błędów |

- Pliki do zamówienia: `lampa_led/lampa_led_gerber_JLCPCB.zip` i `usb_telefon/usb_telefon_gerber_JLCPCB.zip`. Parametry: FR4 1,6 mm, 2 warstwy, HASL bezołowiowy, 1 oz miedzi (2 oz lepiej oddaje ciepło).
- Projekty KiCad 9 (`*.kicad_pcb`) generuje skrypt `gen_pcb.py`. Po zmianie wystarczy go uruchomić ponownie:
  `/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 gen_pcb.py`
- Footprinty LED, rezystorów i PTC to wersje *HandSolder*, czyli z dłuższymi polami, wygodniejszymi do lutowania grotem.

## Do sprawdzenia przed zamówieniem

1. **Polaryzacja LED.** W footprincie duże pole to katoda (GND). U części producentów diod 2835 jest odwrotnie. Przed zamówieniem płytek sprawdź to w karcie katalogowej diod, które kupujesz.
2. **Gniazdo USB-A.** Footprint jest dla Molex 67643. Jeśli kupisz tańszy zamiennik, porównaj rozstaw pinów i nóżek obudowy.
3. **Ciepło w oprawie.** Oprawa w iteracji 2 ma szczeliny wentylacyjne i inserty M3. Szacunek ręczny, bez symulacji i pomiaru: 55–70 °C na płytce w ciepłym pokoju. Po złożeniu zmierz temperaturę płytki po 30 minutach świecenia.
4. **Część 230 V.** Połączenia L, N i PE powinna wykonać lub sprawdzić osoba z uprawnieniami elektrycznymi, zanim podłączysz wtyczkę.

5. **Zwarcie jednej diody.** Rezystor 33 Ω wydziela wtedy ok. 0,76 W przy dopuszczalnych 0,25 W, a bezpieczniki nie zadziałają. Jeśli któraś dioda nie świeci, wyłącz lampę. Płytki testuj z ładowarki USB lub zasilacza laboratoryjnego, nigdy z odkrytego LRS-50.
6. **Zaciski LRS-50** według karty katalogowej, kolejno: L, N, PE, −V, +V.

## TODO

- Aplikacja na telefon do skanowania: później.
- Opcjonalnie wyłącznik lamp, np. osobny przełącznik na skrzynce, jeśli lampy nie mają świecić zawsze razem z zasilaniem.
