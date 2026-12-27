# Montaż

Kolejność składania skanera. Numery i litery części: [rysunek montażowy](rysunek-montazowy.png). Śruby i pozostałe zakupy: [BOM_skaner.xlsx](BOM_skaner.xlsx).

> **Status:** instrukcja powstała na podstawie modelu. Nikt jeszcze według niej skanera nie złożył.

> **230 V:** połączenia sieciowe powinna wykonać lub sprawdzić osoba z uprawnieniami elektrycznymi, zanim włączysz prąd.

![Rysunek montażowy](rysunek-montazowy.png)

## Przygotowanie

Narzędzia: klucze imbusowe 2,5–6 mm, klucz płaski 8 mm, gwintownik M8, lutownica z grotem do insertów, lutownica do elektroniki, miara i kątownik, nożyk.

### Polutuj płytki LED

- Według schematu płytki LED.
- Najpierw rezystory, potem diody, na końcu złącze.
- Sprawdź ją z ładowarki USB 5 V (min. 2 A) albo zasilacza laboratoryjnego z ograniczeniem prądu, nigdy z odkrytego zasilacza MeanWell.
- Mają świecić wszystkie 16 diod. Jeśli któraś nie świeci, odłącz prąd i szukaj zwarcia: jej rezystor może się przegrzewać.

## Składanie

### 1. Skręć cztery części spodu

- Najpierw wtop inserty M4 od spodu (stopki) i M3 w słupki osłon i zaczepów zasilacza.
- Skręć połówki śrubami M5 × 25, na równym blacie.

### 2. Przykręć stopki

- Odwróć spód. 10 stopek z TPU, śruby M4 × 10.
- Dwie skrajne tylne idą na wystające pięty.

### 3. Włóż sprężyny i płyty kołyski

- Wtop po 2 inserty M4 od spodu każdej płyty.
- 8 sprężyn, po 4 na płytę: postaw każdą na słupku w środku tulei i nałóż płyty, tłoczki wchodzą w tuleje.
- Przed drukiem spodu zmierz sprężyny: drut 1 mm, Ø 20 mm, długość 71 mm. Sprawdź jedną na wadze kuchennej: ściśnięta o 40 mm powinna pokazać ok. 600–730 g.
- Naciśnij płytę: ma chodzić równo, bez zacinania. Jeśli trze, przeszlifuj tłoczki.

### 4. Wkręć ograniczniki płyt

- Połóż spód na boku i przytrzymaj płyty. Od dołu, przez wieżyczki, wkręć śruby M4 × 60 w inserty, do oporu, z klejem do gwintów.
- Długi klucz imbusowy 3 mm.
- Płyty mają się zatrzymywać same, ok. 4 mm nad poziomem szyby.

### 5. Włóż belkę i kolumnę

- Nagwintuj M8 w obu czołach belki. Wsuń nakrętki T: 4 z przodu, 4 na górze pod zawiasy i 1 z tyłu do uziemienia.
- W prawy rowek kolumny wsuń 1 dodatkową nakrętkę na uziemienie, najniżej.
- Belka wystaje równo po 12 mm z każdej strony.
- Kolumnę wstaw w gniazdo do dna i skręć 4 śrubami M6 × 16. Sprawdź kątownikiem pion.

### 6. Zamontuj zasilacz i uziemienie

- Wtyczka cały czas odłączona. Połączenia 230 V niech wykona lub sprawdzi osoba z uprawnieniami elektrycznymi, zanim włączysz prąd.
- Wsuń zasilacz zaciskami w stronę kolumny i przykręć 2 zaczepy na słupkach. Żadna śruba nie wchodzi w obudowę zasilacza.
- Kolejność według karty LRS-50, licząc od tyłu skanera: L, N, PE, −V, +V. Porównaj z etykietą. L, N i PE mają być za przegrodą, oba zaciski 5 V przed nią. Jeśli etykieta mówi co innego, nie podłączaj.
- Gniazdo IEC wciśnij w tylną ściankę. Przewody 230 V tylko za przegrodą, w izolowanych konektorach, spięte opaskami do kotew.
- PE: z gniazda do zasilacza, do kolumny i przez wycięcie w przegrodzie do belki. Oczka mają leżeć wprost na aluminium, w wycięciach spodu: zeskrob pod nimi anodę. Kolejność od łba: płaska podkładka, ząbkowana, oczko. Śruba M6 × 12 nie może oprzeć się o dno rowka. Miernikiem sprawdź przejście od bolca PE do obu profili, po dokręceniu i ponownie po kilku tygodniach.
- Na koniec przykręć pomarańczową osłonę „230 V” nad zaciski L, N i PE (2 śruby M3). Drukuj ją z PETG V0.

### 7. Bezpieczniki i przewody 5 V

- Trzy osobne odcinki, każdy z bezpiecznikiem tuż przy zasilaczu: lampa prawa 2 A, lampa lewa 2 A, USB 3 A. Bezpiecznik na przewodzie czerwonym (+5 V).
- Zmierz oprawki, zanim wydrukujesz spód: gniazda są na szerokość ok. 11–12 mm.
- Lampy: przez otwory w bocznych ściankach. USB: w tylnym rowku kolumny, z zapasem 60 cm u góry.

### 8. Załóż osłony tylne

- 8 śrub M3 × 10. Pod osłoną jest 230 V. Wtyczkę podłącz dopiero po sprawdzeniu połączeń przez osobę z uprawnieniami i przy przykręconych obu osłonach.

### 9. Przykręć skrzydła boczne

- Przewód lampy przeciągnij przez kanał skrzydła.
- Nasuń skrzydło na koniec belki: śruba M8 w belkę i 2 śruby M5 × 60 na wylot. Dokręć mocno: stal ściska warstwy druku.

### 10. Przykręć zawiasy do belki

- Przez okienka w osłonie, w nakrętki T. Równo od środka: 200 mm do środka zawiasu.

### 11. Zawieś zaciski tylne na zawiasach

- Zanim wydrukujesz zaciski tylne: nakręć na sprężynę gazową płaskie oczka i zmierz ją wysuniętą, między środkami otworów. Model zakłada 195 mm. Przy innej długości zmień parametr „Górne mocowanie siłownika” na 240 mm minus wynik.
- Wtop inserty M4 w dolne szczęki i M6 w boczne ucha, włóż stalowe tulejki w ścianki.
- Wsuń języki zacisków między policzki zawiasów, osie M5 z nakrętką samokontrującą, nie dokręcaj na sztywno.
- Opuść zaciski na płasko.

### 12. Skręć ramę szyby

- Zmierz szybę, zanim wydrukujesz zaciski: rama ma tylko ok. 0,5 mm luzu z każdej strony.
- Wtop inserty M4 w zaciski, w języki łączników i w uchwyt. W zaciski narożne wtop od spodu insert M3 nad gniazdem, włóż magnes i przykręć go śrubą M3 × 8 stożkową.
- Połącz zaciski narożne z tylnymi i z uchwytem: 8 śrub M4 × 10 z zewnątrz. Rama ma leżeć płasko.

### 13. Połóż szybę w zaciskach

- Ostrożnie: szyba waży ok. 4,8 kg, pracuj w rękawicach i we dwie osoby.
- Na dolne szczęki przyklej docięte paski porowatego EPDM 3 mm.
- Połóż szybę na uszczelkach, w środku ramy. Nie może dotykać siłą żadnej ścianki.

### 14. Dociśnij szybę nakładkami

- Na szybę górne paski EPDM, na nie nakładki.
- Śruby M4 × 20 przez nakładki i tulejki w inserty: dokręć, aż nakładka oprze się o tulejki. Pianka ściska się wtedy z 3 do 1,5 mm.
- Jeśli idzie bardzo ciężko, uszczelka jest za twarda: nie dokręcaj na siłę.
- Przed podniesieniem pociągnij uchwyt do siebie: szyba nie może się przesuwać.
- Jeśli kiedyś będziesz wyjmować szybę, najpierw zdejmij sprężyny gazowe. Bez ciężaru szyby rama gwałtownie odskoczy.

### 15. Nasuń osłonę kolumny i wysięgnik

- Obie części z góry, na profil. Przewód USB przeciągnij kanałem do kieszeni na końcu wysięgnika.
- Ze względu na druk otwory po lewej mają cienką skórkę: przebij ją śrubokrętem.
- Skręć 6 śrubami M6.
- Blokada szyby: wtop insert M4 obok otworu osi i wkręć w niego śrubę M4 × 20, ma wystawać ok. 14 mm. Hak załóż na śrubę M5 × 60 z nakrętką samokontrującą. Ma sam opadać na śrubę M4.

### 16. Przykręć skaner do blatu

- Zrób to, zanim pierwszy raz otworzysz szybę: otwarta szyba i wysięgnik mogą przechylić skaner do tyłu.
- Pod dwa otwory z przodu podłóż stopki jako przekładki i wkręć 2 wkręty 4 × 35 mm. Pod blatem nie może być nic, w co trafią.

### 17. Załóż sprężyny gazowe

- Odboju jeszcze nie ma: bez niego szyba odchyla się o ok. 1° dalej i sprężyny wchodzą prawie bez nacisku.
- UNIS003 ma w zestawie końcówki kulowe, które się tu nie mieszczą. Odkręć je i nakręć płaskie oczka M6.
- We dwie osoby: otwórz szybę, aż hak zaskoczy za pętlę na uchwycie, i dodatkowo przywiąż uchwyt do wysięgnika mocną taśmą.
- Wkręcaj lub wykręcaj oczko, aż całkiem wysunięta sprężyna trafi na obie śruby M6. Nie ściskaj jej na siłę.
- Cylindrem w dół, na dole tuleja między skrzydłem a oczkiem, podkładki po obu stronach. Dopiero potem zdejmij taśmę.
- Przy demontażu tak samo: najpierw hak i taśma.

### 18. Przyklej odbój i sprawdź blokadę

- Opuść szybę, przyklej odbój z TPU do noska wysięgnika i poczekaj, aż klej zwiąże.
- Otwórz szybę do końca: hak na wysięgniku ma sam zaskoczyć za pętlę na uchwycie. Zrób 20 prób i za każdym razem pociągnij uchwyt do siebie.
- Nie wkładaj rąk pod szybę, dopóki nie zobaczysz, że hak trzyma. Same sprężyny gazowe trzymają słabo i lekkie trącenie może ją zamknąć.
- Żeby zamknąć: jedną ręką trzymaj uchwyt, kciukiem podnieś języczek haka i opuść szybę. Poniżej ok. 80° opada sama, więc jej nie puszczaj.

### 19. Przykręć kontry i wyreguluj zatrzaski

- Wtop insert M3 w głowicę słupka i przykręć stalową kontrę.
- Przy zamkniętej szybie między magnesem a kontrą ma zostać ok. 1 mm; podkładką M3 dobierz wysokość.

### 20. Złóż i załóż lampy

- Płytka LED na 4 śruby M3, złączem do tyłu. Przewód z kanału skrzydła przełóż za płytkę.
- Dyfuzor zamyka oprawę od przodu. Oprawę przykręć od spodu 2 śrubami M4 × 20.
- Nie zasłaniaj szczelin: tędy wychodzi ciepło.
- Po pierwszym uruchomieniu zmierz temperaturę płytki po 30 minutach. Powyżej 65 °C wyłącz lampy: PETG zaczyna wtedy mięknąć.

### 21. Schowaj gniazdo USB w wysięgniku

- Podłącz przewód, wsuń płytkę od lewej, złączem do okienka po prawej.
- Zmierz napięcie na gnieździe, potem zamknij pokrywkę.

### 22. Załóż ramę i wkładkę na telefon

- Rama: 4 śruby M4 × 20 od spodu, zostaje na stałe.
- Wkładka: 4 śruby M3 z góry, w podłużnych otworach. Inny telefon wymaga tylko innej wkładki.

### 23. Włóż telefon i ustaw obiektyw

- Zmierz telefon, zanim wydrukujesz wkładkę.
- Wsuń go od prawej, ekranem do góry. Przesuń wkładkę, aż obiektyw stanie nad środkiem szyby, i dokręć.
