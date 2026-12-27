# Generuje dwie płytki KiCad 9: lampa LED (2 szt.) i gniazdo USB dla telefonu.
# Uruchamiać pythonem z KiCada:
#   /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 gen_pcb.py
import os
import wx
_app = wx.App(False)
import pcbnew

FP = "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints"
OUT = os.path.dirname(os.path.abspath(__file__))
mm = pcbnew.FromMM
O = (100.0, 100.0)  # board origin on the KiCad sheet


def P(x, y):
    return pcbnew.VECTOR2I(mm(O[0] + x), mm(O[1] + y))


def new_board():
    b = pcbnew.BOARD()
    ds = b.GetDesignSettings()
    ds.SetCopperLayerCount(2)
    ds.m_TrackMinWidth = mm(0.25)
    ds.m_MinClearance = mm(0.25)
    return b


def net(b, name):
    n = b.FindNet(name)
    if n is None:
        n = pcbnew.NETINFO_ITEM(b, name)
        b.Add(n)
    return n


def outline(b, w, h, r=2.0):
    # rounded rectangle centred on origin, w x h
    x0, y0, x1, y1 = -w / 2, -h / 2, w / 2, h / 2
    segs = [((x0 + r, y0), (x1 - r, y0)), ((x1, y0 + r), (x1, y1 - r)),
            ((x1 - r, y1), (x0 + r, y1)), ((x0, y1 - r), (x0, y0 + r))]
    for a, c in segs:
        s = pcbnew.PCB_SHAPE(b)
        s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(P(*a)); s.SetEnd(P(*c))
        s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.1))
        b.Add(s)
    for cx, cy, sx, sy in [(x0 + r, y0 + r, x0, y0 + r), (x1 - r, y0 + r, x1 - r, y0),
                           (x1 - r, y1 - r, x1, y1 - r), (x0 + r, y1 - r, x0 + r, y1)]:
        s = pcbnew.PCB_SHAPE(b)
        s.SetShape(pcbnew.SHAPE_T_ARC)
        s.SetCenter(P(cx, cy)); s.SetStart(P(sx, sy))
        s.SetArcAngleAndEnd(pcbnew.EDA_ANGLE(90, pcbnew.DEGREES_T))
        s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.1))
        b.Add(s)


def place(b, lib, name, ref, val, x, y, rot=0, back=False):
    fp = pcbnew.FootprintLoad(f"{FP}/{lib}.pretty", name)
    fp.SetReference(ref); fp.SetValue(val)
    fp.SetPosition(P(x, y))
    if rot:
        fp.SetOrientationDegrees(rot)
    b.Add(fp)
    if back:
        fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_TOP_BOTTOM)
    fp.Value().SetVisible(False)
    return fp


def pad(fp, num):
    return [p for p in fp.Pads() if p.GetNumber() == num]


def setnet(fp, num, n):
    for p in pad(fp, num):
        p.SetNet(n)


def track(b, a, c, n, w=0.5, layer=pcbnew.F_Cu):
    t = pcbnew.PCB_TRACK(b)
    t.SetStart(a); t.SetEnd(c); t.SetWidth(mm(w)); t.SetLayer(layer); t.SetNet(n)
    b.Add(t)


def via(b, pos, n, d=0.8, drill=0.4):
    v = pcbnew.PCB_VIA(b)
    v.SetPosition(pos); v.SetWidth(mm(d)); v.SetDrill(mm(drill)); v.SetNet(n)
    b.Add(v)


def zone(b, n, layer, w, h, inset=0.5):
    z = pcbnew.ZONE(b)
    z.SetLayer(layer); z.SetNet(n)
    z.SetLocalClearance(mm(0.3))
    z.SetMinThickness(mm(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL)
    ol = z.Outline(); ol.NewOutline()
    x0, y0, x1, y1 = -w / 2 + inset, -h / 2 + inset, w / 2 - inset, h / 2 - inset
    for x, y in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]:
        ol.Append(P(x, y))
    b.Add(z)
    return z


def hole(b, x, y, d=3.2):
    fp = pcbnew.FootprintLoad(f"{FP}/MountingHole.pretty", "MountingHole_3.2mm_M3")
    fp.SetPosition(P(x, y)); fp.SetReference(""); b.Add(fp)
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)


def text(b, s, x, y, size=1.5, layer=pcbnew.F_SilkS, mirror=False):
    t = pcbnew.PCB_TEXT(b)
    t.SetText(s); t.SetPosition(P(x, y)); t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(size * 0.15))
    if mirror:
        t.SetMirrored(True)
    b.Add(t)


def finish(b, name):
    path = os.path.join(OUT, name, name + ".kicad_pcb")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    b.Save(path)
    # zones are filled on a reloaded board (filling a board built in memory crashes)
    b2 = pcbnew.LoadBoard(path)
    pcbnew.ZONE_FILLER(b2).Fill(b2.Zones())
    b2.Save(path)
    print("saved", path)


# ---------------------------------------------------------------- lamp board
# 180 x 48 mm (fits the lamp housing pocket), 16 LEDs 2835 in two rows,
# each with its own 33 ohm resistor straight from +5 V. PTC at the input.
W, H = 180.0, 48.0
b = new_board()
outline(b, W, H)
VIN, V5, GND = net(b, "VIN"), net(b, "+5V"), net(b, "GND")
for x, y in [(-84, -18), (84, -18), (-84, 18), (84, 18)]:
    hole(b, x, y)

xs = [-74 + 20 * i for i in range(8)]  # -74 .. 66
n = 0
for row, yl in enumerate((-10.0, 10.0)):
    for x in xs:
        n += 1
        ln = net(b, f"L{n}")
        led = place(b, "LED_SMD", "LED_PLCC_2835_Handsoldering", f"D{n}", "LED 2835 CRI90 5000K", x, yl)
        # pad1 = K (big pad) at x-1.05, pad2 = A at x+1.525
        setnet(led, "1", GND); setnet(led, "2", ln)
        ry = yl + (5.0 if yl < 0 else -5.0)  # resistor toward the board centre
        r = place(b, "Resistor_SMD", "R_1206_3216Metric_Pad1.30x1.75mm_HandSolder", f"R{n}", "33R 1206", x + 4.0, ry)
        # R pad1 at x+4-1.4 -> +5V pour, pad2 at x+4+1.4 -> LED anode
        setnet(r, "1", V5); setnet(r, "2", ln)
        track(b, P(x + 1.525, yl), P(x + 5.4, yl), ln, 0.6)
        track(b, P(x + 5.4, yl), P(x + 5.4, ry), ln, 0.6)
        # cathode heat pad -> GND plane on the back, 4 vias
        for dx in (-1.6, -0.5):
            for dy in (-0.6, 0.6):
                via(b, P(x + dx, yl + dy), GND)

# input: screw terminal on the BACK (LED side stays flat to the diffuser), PTC on top
tb = place(b, "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal",
           "J1", "MKDS 1,5/2-5,08", 80.0, -2.54, rot=90, back=True)
setnet(tb, "1", VIN); setnet(tb, "2", GND)
f = place(b, "Fuse", "Fuse_1812_4532Metric_Pad1.30x3.40mm_HandSolder", "F1", "PTC 1812 1,5A", 80.0, -10.5, rot=90)
p1 = pad(tb, "1")[0].GetPosition()
fa, fb = pad(f, "1")[0], pad(f, "2")[0]
near, far = (fa, fb) if abs(fa.GetPosition().y - p1.y) < abs(fb.GetPosition().y - p1.y) else (fb, fa)
near.SetNet(VIN); far.SetNet(V5)
q = near.GetPosition()
track(b, p1, pcbnew.VECTOR2I(p1.x, q.y), VIN, 1.5)
track(b, pcbnew.VECTOR2I(p1.x, q.y), q, VIN, 1.5)
KEEP_Y0 = (q.y - mm(O[1])) / 1e6 - 1.0

# +5V pour on top except the input corner, GND pour on the back
zone(b, V5, pcbnew.F_Cu, W, H)
zone(b, GND, pcbnew.B_Cu, W, H)
# keep +5V pour away from VIN/terminal area
ka = pcbnew.ZONE(b); ka.SetIsRuleArea(True); ka.SetDoNotAllowCopperPour(True); ka.SetDoNotAllowFootprints(False)
ka.SetDoNotAllowTracks(False); ka.SetDoNotAllowVias(False); ka.SetDoNotAllowPads(False)
ka.SetLayer(pcbnew.F_Cu)
o = ka.Outline(); o.NewOutline()
for x, y in [(74.5, KEEP_Y0), (89.5, KEEP_Y0), (89.5, 5.5), (74.5, 5.5)]:
    o.Append(P(x, y))
b.Add(ka)

text(b, "SKANER - LAMPA LED  5V / ~1A  v0.1", -20, 21.0, 1.6)
text(b, "+5V", 88.0, -7.5, 1.3, pcbnew.B_SilkS, True)
text(b, "GND", 88.0, 2.5, 1.3, pcbnew.B_SilkS, True)
text(b, "SKANER LAMPA LED v0.1", 0, 0, 2.0, pcbnew.B_SilkS, True)
finish(b, "lampa_led")

# ---------------------------------------------------------------- USB board
# 18 x 30 mm, USB-A (Molex 67643) for the phone cable, D+ shorted to D- (dedicated
# charging port), PTC 2 A, screw terminal for 5 V from the PSU.
W2, H2 = 18.0, 34.0
b = new_board()
outline(b, W2, H2, 1.5)
VIN, VBUS, GND = net(b, "VIN"), net(b, "VBUS"), net(b, "GND")
DD = net(b, "DPDM")
# USB: opening on the bottom edge (+y). Footprint pin1 at origin, body to +y 13.5.
usb = place(b, "Connector_USB", "USB_A_Molex_67643_Horizontal", "J2", "USB-A Molex 67643", -3.5, 3.5)
setnet(usb, "1", VBUS); setnet(usb, "2", DD); setnet(usb, "3", DD); setnet(usb, "4", GND); setnet(usb, "5", GND)
tb = place(b, "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal",
           "J1", "MKDS 1,5/2-5,08", -2.54, -11.5)
setnet(tb, "1", VIN); setnet(tb, "2", GND)
f = place(b, "Fuse", "Fuse_1812_4532Metric_Pad1.30x3.40mm_HandSolder", "F1", "PTC 1812 2A", 0, -3.2)
setnet(f, "1", VIN); setnet(f, "2", VBUS)
g = lambda fp, n: pad(fp, n)[0].GetPosition()
# D+ to D- short (pins 2 and 3)
track(b, g(usb, "2"), g(usb, "3"), DD, 0.4)
# VIN: terminal pin1 -> PTC pad1
a = g(tb, "1"); c = g(f, "1")
track(b, a, pcbnew.VECTOR2I(a.x, c.y), VIN, 1.2)
track(b, pcbnew.VECTOR2I(a.x, c.y), c, VIN, 1.2)
# VBUS: PTC pad2 -> USB pin1 (on the back to avoid crossing)
a = g(f, "2"); c = g(usb, "1")
via(b, a + pcbnew.VECTOR2I(mm(0.0), mm(1.9)), VBUS, 1.0, 0.5)
track(b, a, a + pcbnew.VECTOR2I(0, mm(1.9)), VBUS, 1.0)
track(b, a + pcbnew.VECTOR2I(0, mm(1.9)), pcbnew.VECTOR2I(c.x, a.y + mm(1.9)), VBUS, 1.0, pcbnew.B_Cu)
track(b, pcbnew.VECTOR2I(c.x, a.y + mm(1.9)), c, VBUS, 1.0, pcbnew.B_Cu)
zone(b, GND, pcbnew.B_Cu, W2, H2, 0.4)
zone(b, GND, pcbnew.F_Cu, W2, H2, 0.4)
text(b, "+5V", -2.54, -15.9, 1.0)
text(b, "GND", 2.54, -15.9, 1.0)
text(b, "USB TEL v0.1", 0, -6.5, 1.0, pcbnew.B_SilkS, True)
finish(b, "usb_telefon")
