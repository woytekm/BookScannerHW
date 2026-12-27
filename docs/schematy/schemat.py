# Schemat elektryczny skanera (v0.2), trzy bloki w osobnych plikach.
# Wymaga: pip install schemdraw matplotlib. Uruchom: python3 schemat.py
import os
import schemdraw
import schemdraw.elements as elm

OUT = os.path.dirname(os.path.abspath(__file__))
schemdraw.config(fontsize=11, unit=2.5)
RED = "#c0392b"


def save(d, name):
    for ext in ("svg", "png"):
        d.save(os.path.join(OUT, f"{name}.{ext}"), dpi=150)


# ------------------------------------------------ 1. skrzynka zasilacza
d = schemdraw.Drawing(show=False)
d += elm.Label().at((0, 5.2)).label("1. Komora zasilacza w podstawie – 230 V, tylko pod zamkniętą osłoną", loc="right", fontsize=13)
iec = elm.Ic(pins=[elm.IcPin(name="PE", side="right", slot="1/3"),
                   elm.IcPin(name="N", side="right", slot="2/3"),
                   elm.IcPin(name="L", side="right", slot="3/3")],
             size=(2.2, 3), label="Gniazdo IEC C14\nz bezpiecznikiem 1 A T\ni wyłącznikiem", lblloc="bottom").at((0, -1.5))
d += iec
psu = elm.Ic(pins=[elm.IcPin(name="FG", side="left", slot="1/3"),
                   elm.IcPin(name="N", side="left", slot="2/3"),
                   elm.IcPin(name="L", side="left", slot="3/3"),
                   elm.IcPin(name="-V", side="right", slot="1/2"),
                   elm.IcPin(name="+V", side="right", slot="2/2")],
             size=(2.6, 3), label="MeanWell LRS-50-5\n5 V / 10 A", lblloc="bottom").at((6, -1.5))
d += psu
d += elm.Wire().at(iec.L).to(psu.L)
d += elm.Wire().at(iec.N).to(psu.N)
d += elm.Wire().at(iec.PE).to(psu.FG).color("green")
x = psu["+V"][0]
yp = psu["+V"][1]
d += elm.Line().at(psu["+V"]).right().length(1.5).color(RED).label("+5V", loc="top", fontsize=9)
bus = x + 1.5
d += elm.Line().at((bus, yp)).to((bus, yp + 2.4)).color(RED)
for i, (amp, cel) in enumerate([("2 A", "lampa lewa"), ("2 A", "lampa prawa"), ("3 A", "płytka USB")]):
    y = yp + 2.4 - 1.2 * i
    d += elm.Dot().at((bus, y)).color(RED)
    d += elm.Fuse().at((bus, y)).right().label(amp, loc="top", fontsize=9)
    d += elm.Dot(open=True).label("+5V " + cel, loc="right", fontsize=10)
d += elm.Line().at(psu["-V"]).right().length(4).label("GND (3 osobne żyły)", loc="bottom", fontsize=9)
pe = (iec.PE[0] + 1.6, iec.PE[1])
d += elm.Dot().at(pe).color("green")
d += elm.Line().at(pe).down().length(2.8).color("green")
d += elm.Line().right().length(1.2).color("green").label("PE do obu profili alu", loc="right", fontsize=10)
d += elm.Label().at((bus, psu["-V"][1] - 1.6)).label(
    "Bezpieczniki samochodowe w oprawkach na przewód,\n"
    "tuż przy zacisku +V. Mają chronić przewody 2×0,75 mm²\n"
    "na całej długości. PTC na płytkach chronią to, co za nimi.",
    loc="right", fontsize=10)
save(d, "schemat_1_zasilacz")

# ------------------------------------------------ 2. płytka lampy (×2)
d = schemdraw.Drawing(show=False)
d += elm.Label().at((0, 2.2)).label("2. Płytka LAMPA LED (2 szt., identyczne) – 180 × 48 mm", loc="right", fontsize=13)
d += elm.Dot(open=True).at((0, 0)).label("J1 +5V", loc="left")
f = elm.Fuse().at((0, 0)).right().label("F1  PTC 2 A (1812)", loc="top")
d += f
gy = -5.6
d += elm.Dot(open=True).at((0, gy)).label("J1 GND", loc="left")
xs = [f.end[0] + 1.0 + i * 2.6 for i in range(3)] + [f.end[0] + 1.0 + 3 * 2.6 + 1.6]
labels = [("R1", "D1"), ("R2", "D2"), ("R3", "D3"), ("R16", "D16")]
d += elm.Line().at(f.end).to((xs[-1], 0)).color(RED)
for xi, (r, dd) in zip(xs, labels):
    d += elm.Dot().at((xi, 0)).color(RED)
    d += elm.Resistor().at((xi, 0)).down().length(2.4).label(f"{r}\n33 Ω", loc="bottom", fontsize=9)
    d += elm.LED().down().length(3.2).label(dd, loc="bottom", fontsize=9)
    d += elm.Dot().at((xi, gy))
d += elm.Label().at(((xs[2] + xs[3]) / 2, -2.8)).label("…", fontsize=18)
d += elm.Line().at((0, gy)).to((xs[-1], gy))
d += elm.Label().at((xs[-1] + 1.6, -1.0)).label(
    "16 gałęzi: rezystor 33 Ω (1206) + LED 2835\n"
    "LED: biała 5000 K, CRI ≥ 90, Vf ≈ 2,9 V\n"
    "I ≈ (5 − 2,9) / 33 ≈ 64 mA na diodę\n"
    "Płytka: ≈ 1,05 A, ≈ 5,2 W\n"
    "Prąd stały – bez PWM, więc bez migotania\n"
    "i prążków na zdjęciach z telefonu.",
    loc="right", fontsize=10)
save(d, "schemat_2_lampa")

# ------------------------------------------------ 3. płytka USB telefonu
d = schemdraw.Drawing(show=False)
d += elm.Label().at((0, 2.2)).label("3. Płytka USB TELEFON – 18 × 34 mm, na wysięgniku", loc="right", fontsize=13)
d += elm.Dot(open=True).at((0, 0)).label("J1 +5V", loc="left")
f = elm.Fuse().at((0, 0)).right().label("F1  PTC 2 A (1812)", loc="top")
d += f
usb = elm.Ic(pins=[elm.IcPin(name="4 GND", side="left", slot="1/4"),
                   elm.IcPin(name="3 D+", side="left", slot="2/4"),
                   elm.IcPin(name="2 D−", side="left", slot="3/4"),
                   elm.IcPin(name="1 VBUS", side="left", slot="4/4")],
             size=(2.6, 3.4), label="J2  USB-A\nMolex 67643", lblloc="bottom").anchor("1 VBUS").at((f.end[0] + 3.0, 0))
d += usb
d += elm.Line().at(f.end).to(usb["1 VBUS"]).color(RED)
d += elm.Dot(open=True).at((0, usb["4 GND"][1])).label("J1 GND", loc="left")
d += elm.Line().at((0, usb["4 GND"][1])).to(usb["4 GND"])
d += elm.Line().at(usb["2 D−"]).left().length(0.7)
d += elm.Line().down().toy(usb["3 D+"][1])
d += elm.Line().right().tox(usb["3 D+"][0])
d += elm.Label().at((usb["1 VBUS"][0] + 3.2, -1.2)).label(
    "D+ zwarte z D−: telefon widzi zwykłą ładowarkę\n"
    "(USB BC 1.2, port DCP) i bierze do ~1,5 A.\n"
    "Kabel USB-A → USB-C do telefonu.",
    loc="right", fontsize=10)
save(d, "schemat_3_usb")
