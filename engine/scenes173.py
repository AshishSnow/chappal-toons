"""'THOSE ARE FOR GUESTS!' (guest_cookies). Original, general-audience comedy short, 24 s, HYBRID look
(sketch characters with MOM / SON / DAD on their shirts) in the 3D living room (set3d.living + couch) and the 3D
front hallway (set3d.hall, door opens). NEW: a 3D coffee table with Mom's 'company' cookie platter + a 'FOR GUESTS'
tent card, a disguise kit (top hat, glasses, giant fake handlebar moustache), a crayon edit of the card.
Shape (02:00 UTC slot winners, 14 days: Batteries NOT included 2214, Mom said NO -> ask Dad 1335, Uncle's drum
1294, food at home 1272): kid tries a rule-loophole 3x, escalating -> fails every time -> twist: the parent does
the exact same thing (he learned it from Dad).
Hook:   medium: kid frozen mid-grab over the cookie platter, sparkly eyes; Mom pointing + shouting
        '"THOSE ARE / FOR GUESTS!!"' + caption 'MOM'S "GUEST" COOKIES:'
Beat 1: wide: #1 THE TIPTOE Mom on the couch sipping, eyes closed; kid tiptoes in, hand over the platter ->
        Mom (eyes still closed) '"GUESTS."' -> kid freezes '"How does she / KNOW?!"'
Beat 2: low-angle Dutch, hallway: #2 THE DISGUISE *DING-DONG!* -> door opens: the kid in a top hat, glasses and a
        giant fake moustache '"Good evening. / I am a GUEST."' -> the moustache slides off *plop.* -> Mom '"...Nice try."'
Insert: macro: #3 THE EDIT the 'FOR GUESTS' card, kid's crayon scribbles out GUESTS, writes ME! -> Mom's hand slaps a
        sticky note 'NOPE.' over it *SLAP!* (kid bubble)
Close-up: kid '"WHEN DO THE / GUESTS COME?!"' (shout) (Mom bubble)
Twist:  hallway medium: *DING-DONG!* kid '"GUESTS!!"' -> Mom opens with the platter -> DAD in the SAME disguise
        '"Good evening. / I am a GUEST."' -> Mom '"...REALLY?!"' -> kid *YOINK!* grabs a cookie behind her ->
        PLOT TWIST: HE LEARNED IT FROM DAD. -> hook loop."""
from eng3 import *
import sys, subprocess
import numpy as np, cv2
import doodle
from doodle import INK, fl, ink
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes170 as TL
import scenes172 as DS
import scenes13
from scenes13 import card as _card13, cookie
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring, breathe
from set3d import mix, poly, lin, rrect, soft_shadow

_F = DB._F
eio = DB.eio
shadows = DB.shadows

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); BLUE = hx('6fa8ff')
KIDC = DB.KIDC
MOM = DB.MOM
DADC = DB.DADC
SPECS = hx('2a2026')
KID_D = dict(KIDC, glasses=SPECS)
DAD_D = dict(DADC, glasses=SPECS)
N = 720
GND = DB.GND
SEAT = DS.SEAT
TX, TTOP = 1000, 1482        # coffee table centre + top surface (front edge)
STACHE = hx('5a3420')

CAPS = {'p1': [[("MOM'S \"GUEST\"", OUT)], [("COOKIES:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE LEARNED IT", OUT)], [("FROM DAD.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ people
def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=800, f_=1, ch=KIDC):
    return DB.person(ctx, ch, DB.KK, x, lf, 2, eye, mouth, p, f_)


def mom(ctx, lf, eye='glare', mouth='flat', p=None, x=1260, f_=-1):
    return DB.person(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, p, f_)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=1700, f_=-1, ch=DAD_D):
    return DB.person(ctx, ch, DB.KD, x, lf, 7, eye, mouth, p, f_)


# ------------------------------------------------------------------ disguise props
def top_hat(ctx, b, tilt=0.0, lift=0.0):
    hx_, hy_ = b['head']; R = b['R']
    with HY.prop3d():
        ctx.save(); ctx.translate(hx_, hy_ - R * 0.8 - lift); ctx.rotate(tilt)
        rect_r(ctx, -R * 0.98, -R * 0.09, R * 1.96, R * 0.22, 9); fl(ctx, hx('2a2a3a'), 4)
        rect_r(ctx, -R * 0.6, -R * 1.2, R * 1.2, R * 1.16, 8); fl(ctx, hx('2a2a3a'), 4)
        ctx.rectangle(-R * 0.6, -R * 0.36, R * 1.2, R * 0.22); setc(ctx, RED); ctx.fill()
        rect_r(ctx, -R * 0.48, -R * 1.1, R * 0.16, R * 0.6, 6); setc(ctx, (1, 1, 1, 0.18)); ctx.fill()
        ctx.restore()


def fake_stache(ctx, b, f_=1, drop=0.0, rot=0.0, s=1.0):
    """giant curly handlebar moustache stuck under the nose"""
    hx_, hy = b['head']; R = b['R'] * s
    ctx.save(); ctx.translate(hx_ + b['R'] * 0.1 * f_, hy + b['R'] * 0.44 + drop); ctx.rotate(rot)
    for e in (-1, 1):
        ctx.new_path(); ctx.move_to(0, -R * 0.04)
        ctx.curve_to(e * R * 0.25, -R * 0.2, e * R * 0.55, -R * 0.08, e * R * 0.66, -R * 0.24)
        ctx.curve_to(e * R * 0.78, -R * 0.36, e * R * 0.62, -R * 0.44, e * R * 0.56, -R * 0.32)
        ctx.curve_to(e * R * 0.62, -R * 0.24, e * R * 0.6, -R * 0.06, e * R * 0.38, R * 0.1)
        ctx.curve_to(e * R * 0.2, R * 0.18, e * R * 0.06, R * 0.12, 0, R * 0.06); ctx.close_path()
        fl(ctx, STACHE, 4)
    ctx.restore()


# ------------------------------------------------------------------ cookie table + platter
def tent_card(ctx, x, y, s=1.0, edit=0.0, me=0.0, nope=0.0, rot=-0.04):
    """'FOR GUESTS' tent card, (x, y) = card centre. edit: crayon strike 0..1, me: 'ME!' 0..1, nope: sticky note 0..1"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    poly(ctx, [(-70, -44), (70, -46), (76, 46), (-76, 46)]); fl(ctx, hx('fffdf2'), 3)
    ctx.select_font_face(TITLE_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for t, yy, sz, col in (("FOR", -20, 22, hx('6a5a7a')), ("GUESTS", 12, 34, RED)):
        ctx.set_font_size(sz); e = ctx.text_extents(t)
        ctx.move_to(-e.x_advance / 2, yy); ctx.text_path(t); setc(ctx, col); ctx.fill()
    if edit > 0:     # zig-zag crayon scribble over GUESTS
        n = 9; m = max(1, int(n * edit) + 1)
        ctx.new_path(); ctx.move_to(-62, 0)
        for j in range(1, m):
            u = min(j / (n - 1), edit)
            ctx.line_to(-62 + 124 * u, (8 if j % 2 else -12))
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, hx('2f6bff')); ctx.set_line_width(6); ctx.stroke()
    if me > 0:
        ctx.save(); ctx.translate(10, 40); ctx.rotate(-0.08)
        ctx.set_font_size(30); t = "ME!"[:max(1, int(3 * me + 0.99))]
        ctx.move_to(-30, 0); ctx.text_path(t); setc(ctx, hx('2f6bff')); ctx.fill()
        ctx.restore()
    if nope > 0:
        ctx.save(); ctx.translate(90 * (1 - nope), -4); ctx.rotate(0.06)
        poly(ctx, [(-66, -42), (64, -40), (62, 44), (-64, 46)]); fl(ctx, hx('fff176'), 3)
        ctx.set_font_size(36); e = ctx.text_extents("NOPE.")
        ctx.move_to(-e.x_advance / 2, 14); ctx.text_path("NOPE."); setc(ctx, hx('2a1a3a')); ctx.fill()
        ctx.restore()
    ctx.restore()


PILE = [(-70, 0), (-24, 4), (22, 2), (68, -2), (-46, -16), (2, -16), (48, -18), (-20, -32), (26, -32)]


def platter(ctx, x, y, s=1.0, n=9):
    """oval white serving plate with a pile of choc-chip cookies; (x, y) = plate centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.3); ctx.arc(0, 0, 130, 0, 2 * math.pi); ctx.restore(); fl(ctx, hx('ffffff'), 3)
    ctx.save(); ctx.scale(1, 0.3); ctx.arc(0, 0, 98, 0, 2 * math.pi); ctx.restore(); setc(ctx, hx('e8eef8')); ctx.fill()
    for (dx, dy) in PILE[:n]:
        ctx.save(); ctx.translate(dx, dy - 4); ctx.scale(1, 0.62)
        cookie(ctx, 0, 0, 26)
        ctx.restore()
    ctx.restore()


def coffee_table(ctx, lf, x=TX, top=TTOP, n=9, edit=0.0, me=0.0, nope=0.0):
    w, d = 380, 56
    bot = GND + 8
    soft_shadow(ctx, lambda c, s: rrect(c, x - w / 2 - s, bot - 22 - s, w + 2 * s, 34 + 2 * s, 16), 0, 0, 0.35, spread=12)
    for lx in (x - w / 2 + 18, x + w / 2 - 40):       # legs
        ctx.rectangle(lx, top + 30, 22, bot - top - 30); lin(ctx, lx, 0, lx + 22, 0, [(0, hx('a8743a')), (1, hx('6a4220'))]); ctx.fill()
    # top surface (receding) + front apron
    poly(ctx, [(x - w / 2, top), (x + w / 2, top), (x + w / 2 - 26, top - d), (x - w / 2 + 26, top - d)])
    lin(ctx, 0, top - d, 0, top, [(0, hx('d89a5a')), (1, hx('b8763a'))]); ctx.fill()
    poly(ctx, [(x - 60, top), (x + 60, top), (x + 52, top - d), (x - 52, top - d)]); setc(ctx, hx('e2334f')); ctx.fill()   # red runner
    rrect(ctx, x - w / 2, top - 2, w, 34, 6); lin(ctx, 0, top, 0, top + 34, [(0, hx('c4834a')), (1, hx('8a5428'))]); ctx.fill()
    ctx.rectangle(x - 60, top - 2, 120, 40); setc(ctx, hx('c81e3a')); ctx.fill()
    for k in range(4):   # runner tassels
        ctx.move_to(x - 48 + 32 * k, top + 38); ctx.line_to(x - 48 + 32 * k, top + 52)
    setc(ctx, hx('ffc93c')); ctx.set_line_width(4); ctx.stroke()
    platter(ctx, x - 30, top - 26, 0.95, n)
    tent_card(ctx, x + 128, top - 58, 0.92, edit, me, nope)


def room(lf, **tb):
    def fn(c):
        set3d.living(c, lf, cat=True, star=True)
        set3d.couch(c, lf, x=DS.CX0, w=DS.CW, seat=SEAT, pillow=True)
        coffee_table(c, lf, **tb)
    return fn


def hall(lf, du):
    return lambda c: set3d.hall(c, lf, du)


def hyb(f, cam_, set_fn, chars, txt, living=True, **kw):
    if living:
        old = DB.set_fg; DB.set_fg = TL.set_fg
        try:
            return DB.hybrid(f, cam_, set_fn, chars, txt, **kw)
        finally:
            DB.set_fg = old
    return DB.hybrid(f, cam_, set_fn, chars, txt, **kw)


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1060, 1330, 1.2)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        shadows(ctx, [(800, 110), (1220, 140)])
        k = kid(ctx, lf, 'shock', 'grin', dict(rsh=lerp(30, 62, spring(lf, 0, 9)) + 2 * math.sin(lf * 1.3), rel=-6, lsh=-30, lel=-70,
                                               torso=14, head=-4 + 2 * math.sin(lf * 0.4)), x=800 + 2 * math.sin(lf * 2.1), f_=1)
        DB.sparkle_eyes(ctx, k, lf)
        m = mom(ctx, lf, 'glare', 'shout', dict(rsh=lerp(30, 100, spring(lf, 0, 8)), rel=-8, lsh=-40, lel=-110, torso=-6 + 3 * math.sin(lf * 0.6),
                                                head=-6 + 3 * math.sin(lf * 0.5)), x=1220 + 3 * math.sin(lf * 1.7), f_=-1)
        twitch(ctx, m['head'][0] + m['R'] * 1.1, m['head'][1] - m['R'] * 1.1, lf, 1.0)

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        t = 1 if lf == f else pop(lf, 0, 5)
        label2(ctx, "\"THOSE ARE", "FOR GUESTS!!\"", WHITE, t, 128, col2=GOLD, y=1450)
    z = HOOKCAM[2] + 0.03 * eio(lf / 90)
    return hyb(f, (HOOKCAM[0], HOOKCAM[1], z), room(lf), chars, txt, shake=shake_at(lf, [0], 5, 6))


# ------------------------------------------------------------------ shot 2: wide - #1 the tiptoe
REACH2, GUEST2, KNOW2, PEEK2 = 52, 66, 100, 112


def s2(f):
    c = f - 90   # 0..149

    def chars(ctx):
        # Mom on the couch, eyes closed, sipping her tea
        sip = 0.5 + 0.5 * math.sin(c * 0.08)
        peek = c >= PEEK2
        m = DS.mom_sit(ctx, c, 'smug' if peek else 'closed', 'smile' if c < GUEST2 else ('flat' if not peek else 'grin'),
                       dict(rel=-120 - 20 * sip, head=4 + 2 * math.sin(c * 0.2)), x=DS.LEFTX, f_=1)
        with HY.prop3d():
            DS.mug(ctx, m, 1, c)
        # kid tiptoes in from the right
        if c < REACH2:
            u = eio(clamp(c / REACH2))
            kx = lerp(1780, 1250, u)
            pose = dict(torso=14, lsh=-60, lel=-90, rsh=-40, rel=-100, head=-6)
            pose.update({kk: v for kk, v in DB.run_pose(c, 0.32, 10).items() if kk in ('lhip', 'rhip')})
            bob = 8 * abs(math.sin(c * 0.32))
            shadows(ctx, [(kx, 110)])
            k = DB.stand(ctx, KIDC, kx, DB.KK, P(**dict(pose, eye=blink('smug', c, 2), mouth='grin')), -1, GND - bob)
        else:
            frz = c >= GUEST2
            rec = spring(c, GUEST2 + 2, 7) if frz else 0
            kx = 1250 + 40 * rec
            shadows(ctx, [(kx, 110)])
            reach = spring(c, REACH2, 9)
            k = kid(ctx, c, 'shock' if frz else 'happy', 'open' if frz else 'grin',
                    dict(rsh=lerp(-40, 64, reach) + (40 * rec if frz else 0), rel=-8, lsh=lerp(-60, 40, rec), lel=-60, torso=lerp(14, -6, rec), head=-6),
                    x=kx, f_=-1)
            if frz:
                sweat(ctx, k['head'][0] - k['R'] * 1.05, k['head'][1] - k['R'] * 0.3, c, 1.0)
            else:
                DB.sparkle_eyes(ctx, k, c)

    def txt(ctx):
        label(ctx, "#1: THE TIPTOE", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if 8 <= c < GUEST2:
            label(ctx, "*tiptoe... tiptoe...*", 540, 1450, 110, CYAN, -0.02, pop(c, 8, 13))
        elif GUEST2 <= c < KNOW2:
            label(ctx, "\"GUESTS.\"", 540, 1450, 150, PURPLE, 0.02, pop(c, GUEST2, GUEST2 + 5))
        elif c >= KNOW2:
            label2(ctx, "\"How does", "she KNOW?!\"", WHITE, pop(c, KNOW2, KNOW2 + 5), 120, col2=GOLD, y=1440)
    return hyb(f, (1090, 1300, 1.04 + 0.04 * eio(c / 150)), room(c), chars, txt, shake=shake_at(c, [GUEST2], 4, 5))


# ------------------------------------------------------------------ shot 3: low-angle Dutch, hallway - #2 the disguise
DING3, OPEN3, GUEST3, DROP3, NICE3 = 6, 22, 36, 76, 92
VISX = 1700


def s3(f):
    c = f - 240   # 0..134

    def chars(ctx):
        DB.doorbell(ctx, c, c - DING3 if c >= DING3 else None)
        shadows(ctx, [(1300, 140), (VISX, 110)])
        m = mom(ctx, c, 'normal' if c < GUEST3 + 6 else ('smug' if c < DROP3 else blink('smug', c, 4)), 'flat' if c < NICE3 else 'smile',
                dict(rsh=60, rel=-120, head=4 if c >= GUEST3 else 0), x=1300, f_=1)
        with HY.prop3d():
            DS.mug(ctx, m, 1, c)
        if c >= OPEN3:
            bow = math.sin(clamp((c - GUEST3) / 20) * math.pi) * 18 if c >= GUEST3 else 0
            k = kid(ctx, c, 'smug' if c < DROP3 else 'shock', 'smile' if c < DROP3 else 'open',
                    dict(torso=bow, lsh=30, lel=-110, rsh=14, rel=-15, head=-4 + bow * 0.4), x=VISX, f_=-1, ch=KID_D)
            top_hat(ctx, k, -0.05)
            if c < DROP3:
                fake_stache(ctx, k, -1)
            else:
                u = clamp((c - DROP3) / 10)
                yy = lerp(0, GND - 10 - (k['head'][1] + k['R'] * 0.44), u ** 2)
                fake_stache(ctx, k, -1, drop=yy, rot=-1.2 * u)
                if c >= DROP3 + 14:
                    sweat(ctx, k['head'][0] + k['R'] * 1.05, k['head'][1] - k['R'] * 0.3, c, 1.0)

    def txt(ctx):
        label(ctx, "#2: THE DISGUISE", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
        if DING3 <= c < GUEST3:
            label(ctx, "*DING-DONG!*", 540, 1460, 140, GOLD, 0.03, pop(c, DING3, DING3 + 4))
        elif GUEST3 <= c < DROP3:
            label2(ctx, "\"Good evening.", "I am a GUEST.\"", WHITE, pop(c, GUEST3, GUEST3 + 5), 112, col2=GOLD, y=1450)
        elif DROP3 <= c < NICE3:
            label(ctx, "*plop.*", 540, 1460, 140, CYAN, -0.02, pop(c, DROP3 + 6, DROP3 + 11))
        elif c >= NICE3:
            label(ctx, "\"...Nice try.\"", 540, 1460, 130, PURPLE, 0.02, pop(c, NICE3, NICE3 + 5))
    du = DB.door_open(c, OPEN3)
    return hyb(f, (1550, 1330, 1.1 + 0.04 * c / 135), hall(c, du), chars, txt, living=False, rot=-4, sy=H / 2 + 60,
               shake=shake_at(c, [DING3], 4, 5))


# ------------------------------------------------------------------ shot 4: macro insert - #3 the edit
SCRIB4, ME4, SLAP4, KIDB4 = 6, 30, 58, 64


def s4(f):
    c = f - 375   # 0..89

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        # table top filling the bottom
        with HY.prop3d():
            poly(ctx, [(-60, 1140), (1140, 1140), (1140, 1920), (-60, 1920)]); lin(ctx, 0, 1140, 0, 1920, [(0, hx('d89a5a')), (1, hx('a8682e'))]); ctx.fill()
            poly(ctx, [(300, 1140), (780, 1140), (860, 1920), (220, 1920)]); setc(ctx, hx('e2334f')); ctx.fill()
            platter(ctx, 330, 1250, 2.6, 9)
        edit = clamp((c - SCRIB4) / 20) if c >= SCRIB4 else 0
        me = clamp((c - ME4) / 12) if c >= ME4 else 0
        nope = spring(c, SLAP4 - 4, 8) if c >= SLAP4 - 4 else 0
        sh = 6 * math.sin(c * 2.6) * math.exp(-(c - SLAP4) * 0.25) if c >= SLAP4 else 0
        with HY.prop3d():
            tent_card(ctx, 640 + sh, 860, 4.2, edit, me, min(1, nope), -0.03)
        # the kid's hand with a blue crayon (tip on the card)
        if c < SLAP4 + 4:
            if c < ME4:
                tx_ = 640 - 250 + 500 * edit + 6 * math.sin(c * 1.8)
                ty_ = 860 + (34 if int(c) % 2 else -46)
            else:
                tx_ = 640 + 4.2 * (-20 + 60 * me) + 6 * math.sin(c * 1.5); ty_ = 860 + 4.2 * 34 + 8 * math.sin(c * 2.1)
            inn = eio(clamp(c / 6)); out_ = eio(clamp((c - SLAP4 + 2) / 6)) if c >= SLAP4 - 2 else 0
            tx_ -= 700 * (1 - inn) + 800 * out_; ty_ += 500 * (1 - inn) + 600 * out_
            hx_, hy_ = tx_ - 80, ty_ + 120
            with HY.prop3d():
                ang = math.atan2(ty_ - hy_, tx_ - hx_)
                ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(ang)
                L = math.hypot(tx_ - hx_, ty_ - hy_)
                rect_r(ctx, 0, -14, L - 34, 28, 6); fl(ctx, hx('2f6bff'), 3)                 # crayon
                poly(ctx, [(L - 36, -14), (L - 36, 14), (L, 0)]); fl(ctx, hx('2f6bff'), 3)
                ctx.restore()
                ctx.new_path(); ctx.move_to(hx_ - 40, hy_ - 40); ctx.line_to(hx_ - 380, hy_ + 700); ctx.line_to(hx_ - 140, hy_ + 760); ctx.line_to(hx_ + 50, hy_ + 30); ctx.close_path()
                fl(ctx, KIDC['shirt'], 5)
                ellipse(ctx, hx_, hy_, 58, 50); fl(ctx, KIDC['skin'], 5)
        # Mom's hand slapping the sticky note on
        if c >= SLAP4 - 4:
            u = nope; out_ = eio(clamp((c - SLAP4 - 14) / 8))
            mx = lerp(1300, 760, min(1, u)) + 600 * out_; my = 860
            with HY.prop3d():
                ctx.new_path(); ctx.move_to(mx + 60, my - 50); ctx.line_to(mx + 700, my - 160); ctx.line_to(mx + 700, my + 120); ctx.line_to(mx + 60, my + 60); ctx.close_path()
                fl(ctx, MOM['shirt'], 5)
                ellipse(ctx, mx + 10, my, 80, 66); fl(ctx, MOM['skin'], 5)
                for j in range(3):
                    rect_r(ctx, mx - 110, my - 46 + 30 * j, 110, 26, 13); fl(ctx, MOM['skin'], 4)
        if c >= SLAP4 and c < SLAP4 + 8:
            for j in range(6):
                a = j / 6 * 2 * math.pi
                ctx.move_to(640 + 360 * math.cos(a), 860 + 260 * math.sin(a)); ctx.line_to(640 + 440 * math.cos(a), 860 + 320 * math.sin(a))
            setc(ctx, (1, 1, 1, 1 - (c - SLAP4) / 8)); ctx.set_line_width(10); ctx.stroke()
        soft3d.ON[0], sketch.ON[0] = old
        if c >= KIDB4:
            life.react_bubble(ctx, KIDC, P(eye='shock', mouth='wavy', head=6), c, KIDB4, x=230, y=1150, r=95, ring=GREEN)
        label(ctx, "#3: THE EDIT", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if SCRIB4 <= c < ME4:
            label(ctx, "*scribble scribble*", 540, 1500, 115, CYAN, -0.02, pop(c, SCRIB4, SCRIB4 + 5))
        elif ME4 <= c < SLAP4:
            label(ctx, "\"There. FIXED.\"", 540, 1500, 125, WHITE, 0.02, pop(c, ME4 + 4, ME4 + 9))
        elif c >= SLAP4:
            label(ctx, "*SLAP!*", 540, 1500, 150, ORANGE, 0.03, pop(c, SLAP4, SLAP4 + 4))
    return hyb(f, (TX, 1440, 2.0), room(c), lambda ctx: None, txt, fg=False, blur_bg=13, shake=shake_at(c, [SLAP4], 5, 5))


# ------------------------------------------------------------------ shot 5: close-up - the kid
SHOUT5, MOMB5 = 8, 34


def s5(f):
    c = f - 465   # 0..74

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        cx, cy, Rt = 540 + 3 * math.sin(c * 0.3), 1000, 190
        u = spring(c, SHOUT5, 10) if c >= SHOUT5 else 0
        with HY.prop3d():
            ctx.new_path(); ctx.move_to(cx - 220, H); ctx.curve_to(cx - 230, 1350, cx - 150, 1180, cx, 1170); ctx.curve_to(cx + 150, 1180, cx + 230, 1350, cx + 220, H)
            ctx.close_path(); setc(ctx, KIDC['shirt']); ctx.fill()
        face(ctx, KIDC, P(eye='glare' if c >= SHOUT5 else 'shock', mouth='shout' if c >= SHOUT5 else 'frown',
                          head=-6 * u + 3 * math.sin(c * 0.25)), cx, cy - 10 * u, Rt * (1 + 0.04 * u))
        if c >= SHOUT5:
            twitch(ctx, cx + Rt * 1.1, cy - Rt * 1.05, c, 1.5)
        soft3d.ON[0], sketch.ON[0] = old
        if c >= MOMB5:
            life.react_bubble(ctx, MOM, P(eye='smug', mouth='smile', head=8), c, MOMB5, x=860, y=620, r=100, ring=PURPLE)
        if c >= SHOUT5:
            label2(ctx, "\"WHEN DO THE", "GUESTS COME?!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 5), 118, col2=RED, y=1480)
    return hyb(f, (1000, 1200, 1.9), room(c), lambda ctx: None, txt, fg=False, blur_bg=14)


# ------------------------------------------------------------------ shot 6: hallway medium - twist
DING6, YAY6, OPEN6, GUEST6, REAL6, YOINK6, TW6 = 6, 12, 28, 40, 68, 96, 104


def s6(f):
    c = f - 540   # 0..134

    def chars(ctx):
        DB.doorbell(ctx, c, c - DING6 if c >= DING6 else None)
        shadows(ctx, [(1370, 140), (VISX, 150)])
        # Dad in the doorway, same disguise
        if c >= OPEN6:
            bow = math.sin(clamp((c - GUEST6) / 22) * math.pi) * 16 if c >= GUEST6 else 0
            d = dad(ctx, c, 'smug' if c < REAL6 + 10 else 'shock', 'smile' if c < REAL6 + 10 else 'open',
                    dict(torso=bow, lsh=30, lel=-110, head=-4 + bow * 0.4), x=VISX, f_=-1)
            top_hat(ctx, d, -0.05)
            fake_stache(ctx, d, -1, s=1.05)
            if c >= REAL6 + 10:
                sweat(ctx, d['head'][0] + d['R'] * 1.05, d['head'][1] - d['R'] * 0.3, c, 1.0)
        # Mom with the platter
        mad = c >= REAL6
        m = mom(ctx, c, 'happy' if c < OPEN6 + 6 else ('shock' if c < REAL6 else 'glare'), 'grin' if c < OPEN6 + 6 else ('open' if c < REAL6 else 'shout'),
                dict(rsh=40, rel=-92, lsh=14, lel=-20, head=-4 if mad else 2, torso=-4 if mad else 0), x=1370, f_=1)
        n = 9 if c < YOINK6 else 8
        with HY.prop3d():
            platter(ctx, m['front'][0] + 30, m['front'][1] - 6, 0.62, n)
        if mad:
            twitch(ctx, m['head'][0] + m['R'] * 1.1, m['head'][1] - m['R'] * 1.1, c, 1.0)
        # the kid: jumps at the doorbell, then sneaks a cookie while Mom stares at Dad
        if c < YOINK6 - 8:
            hop = 40 * abs(math.sin((c - YAY6) * 0.35)) if YAY6 <= c < OPEN6 + 10 else 0
            kx = 1170
            shadows(ctx, [(kx, 110)])
            k = DB.stand(ctx, KIDC, kx, DB.KK, P(eye='happy' if YAY6 <= c < GUEST6 else ('shock' if c >= GUEST6 else 'normal'),
                                                  mouth='grin' if c < GUEST6 else 'open', lsh=150 if YAY6 <= c < GUEST6 else 14, lel=10,
                                                  rsh=150 if YAY6 <= c < GUEST6 else 14, rel=10, head=-4), 1, GND - hop)
            if YAY6 <= c < GUEST6:
                DB.sparkle_eyes(ctx, k, c)
        else:
            u = spring(c, YOINK6 - 8, 9)
            kx = lerp(1170, 1230, u)
            shadows(ctx, [(kx, 110)])
            grab = c >= YOINK6
            back = spring(c, YOINK6 + 2, 8) if grab else 0
            k = kid(ctx, c, blink('smug', c, 2), 'grin', dict(rsh=lerp(14, 128, u) - 70 * back, rel=-10 - 60 * back, torso=6 - 10 * back, head=-6), x=kx - 60 * back, f_=1)
            if grab:
                with HY.prop3d():
                    cookie(ctx, k['front'][0] + 6, k['front'][1] - 14, 26)
                DB.sparkle_eyes(ctx, k, c)

    def txt(ctx):
        if DING6 <= c < YAY6 + 2:
            label(ctx, "*DING-DONG!*", 540, 1450, 140, GOLD, 0.03, pop(c, DING6, DING6 + 4))
        elif YAY6 + 2 <= c < GUEST6:
            label(ctx, "\"GUESTS!!\"", 540, 1450, 150, GREEN, -0.02, pop(c, YAY6 + 2, YAY6 + 7))
        elif GUEST6 <= c < REAL6:
            label2(ctx, "\"Good evening.", "I am a GUEST.\"", WHITE, pop(c, GUEST6, GUEST6 + 5), 112, col2=GOLD, y=1440)
        elif REAL6 <= c < YOINK6:
            label(ctx, "\"...REALLY?!\"", 540, 1450, 140, RED, 0.02, pop(c, REAL6, REAL6 + 5))
        elif c >= YOINK6:
            label(ctx, "*YOINK!*", 540, 1450, 150, ORANGE, 0.03, pop(c, YOINK6, YOINK6 + 4))
        if c >= TW6:
            card(ctx, 'p2', f, 540 + TW6)
    du = DB.door_open(c, OPEN6)
    return hyb(f, (1470, 1330, 1.03 + 0.04 * eio(c / 135)), hall(c, du), chars, txt, living=False, shake=shake_at(c, [DING6, REAL6], 4, 5))


def s_loop(f):
    return s1(f, f - 675 + 2)


SHOTS = [(0, s1), (90, s2), (240, s3), (375, s4), (465, s5), (540, s6), (675, s_loop)]
CUTS = [90, 240, 375, 465, 540, 675]


def render1(f):
    sketch.BOIL[0] = int(f) // 5
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    s = fn(f)
    sketch.paper(s)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


def chunk(path, f0, f1):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                          "-pix_fmt", "yuv420p", "-g", "30", path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(bytes(render1(f).get_data()))
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    elif sys.argv[1] == 'chunk':
        chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == 'render':
        import os
        out = sys.argv[2]; nj = max(1, min(8, os.cpu_count() or 2)); step = (N + nj - 1) // nj
        procs, parts = [], []
        for i in range(nj):
            a, b = i * step, min(N, (i + 1) * step)
            if a >= b:
                break
            pth = f'out/_part{i}.mp4'; parts.append(pth)
            procs.append(subprocess.Popen([sys.executable, __file__, 'chunk', pth, str(a), str(b)]))
        for p in procs:
            p.wait()
        with open('out/_parts.txt', 'w') as fh:
            fh.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "out/_parts.txt",
                        "-i", "out/guest_cookies_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
