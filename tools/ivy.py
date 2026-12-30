"""Generates the ivy and concrete wall in the page margins: static/ivy-*.svg, static/wall.svg.

The ivy is grown by a small random walk: runners wander, branch and shrink towards their
tips. Leaves point roughly down and overlap like shingles, in three layers: dark at the
back, lighter in front, which is where the depth comes from. Seeds are fixed, so rerunning
gives identical files; change a seed in top()/bottom()/fringe()/right() for a new shape.

Positioning is in assets/css/extended/vines.css. Run:  python tools/ivy.py
"""
import colorsys, math, pathlib, random

W = 260
STEP = 7
LEAF = ('<g id="a"><path d="M1 2C3-1 8-2 9 2 9 4 8 5 7 6 9 6 11 7 12 9 9 10 7 11 6 13 5 16 3 19 1 21'
        '-1 19-3 16-4 13-5 11-7 10-10 9-9 7-7 6-5 6-6 5-7 4-7 2-6-2-1-1 1 2" fill="#000" opacity=".28"/>'
        '<path d="M0 1C2-2 7-3 8 1 8 3 7 4 6 5 8 5 10 6 11 8 8 9 6 10 5 12 4 15 2 18 0 20'
        '-2 18-4 15-5 12-6 10-8 9-11 8-10 6-8 5-6 5-7 4-8 3-8 1-7-3-2-2 0 1"/>'
        '<path d="M0 1V16M0 3L7 7M0 3L-7 7" stroke="#fff" stroke-width=".7" opacity=".17"/></g>')

def hsl(h, s, l):
    return "#%02x%02x%02x" % tuple(round(c * 255) for c in colorsys.hls_to_rgb(h / 360, l, s))

# a small fixed palette per layer: leaves are grouped by colour, which keeps the files small
BACK = [hsl(118, .22, .17), hsl(108, .24, .20), hsl(128, .20, .22)]
MID = [hsl(114, .23, .25), hsl(104, .25, .28), hsl(124, .20, .27)]
FRONT = [hsl(106, .24, .32), hsl(98, .26, .35), hsl(116, .20, .33), hsl(88, .28, .39)]
OLD = [hsl(44, .34, .38), hsl(28, .34, .32)]

class Ivy:
    def __init__(self, seed, H, up=False, W=W, floor=None):
        self.rng, self.H, self.up, self.W = random.Random(seed), H, up, W
        self.floor = floor or (lambda x: H)      # deepest y allowed at a given x
        self.stems, self.leaves = [], {"back": [], "mid": [], "front": []}

    def runner(self, x, y, ang, length, size, limit, width, depth=0):
        """ang is measured from straight down; positive leans right."""
        g, pts, walked, turn, gap, side = self.rng, [(x, y)], 0, 0.0, 0, 1
        lush = g.uniform(0, 6.28)
        while walked < length:
            left = 1 - walked / length
            turn = turn * .8 + g.gauss(0, .075)
            ang += turn - ang * .045
            if x > limit * (.35 + .65 * left): ang -= .10
            if x > self.W - 45: ang -= .16 + .02 * max(0, x - self.W + 45)
            if x < 6: ang += .10
            x += STEP * math.sin(ang); y += STEP * math.cos(ang); walked += STEP
            if y > self.floor(x) - 6: break
            pts.append((x, y))
            s = size * (.42 + .58 * left ** .7)
            gap -= STEP
            if gap <= 0:
                # foliage comes in clumps, with stretches of bare stem in between
                clump = .5 + .5 * math.sin(walked / 46 + lush)
                n = 1 + (g.random() < clump * .85 * left ** .3) + (g.random() < clump * .4 * left)
                for _ in range(n):
                    side = -side
                    self.leaf(x, y, s * g.uniform(.72, 1.2), side, left)
                gap = s * (.62 + 1.1 * (1 - clump) ** 2)
            if depth < 2 and left > .2 and g.random() < .034:
                self.runner(x, y, ang + g.choice((-1, 1)) * g.uniform(.5, 1.1), length * left * g.uniform(.22, .5),
                            size * .84, limit, width * .65, depth + 1)
        self.stems.append((width, pts))

    def leaf(self, x, y, s, side, left):
        g = self.rng
        x += side * g.uniform(.1, .62) * s; y += g.uniform(-.35, .3) * s
        if x + s * .75 > self.W - 2 or y + s > self.floor(x): return
        rot = -side * g.uniform(4, 48) + g.gauss(0, 9)
        layer = g.choices(("back", "mid", "front"), (.34 * left + .04, .36, .30 + .3 * (1 - left)))[0]
        pal = {"back": BACK, "mid": MID, "front": FRONT}[layer]
        col = g.choice(OLD) if layer != "back" and g.random() < .035 else g.choice(pal)
        self.leaves[layer].append((col, x, y, rot, s / 20 * (1.15 if layer == "back" else 1), g.uniform(.72, 1)))

    def svg(self):
        fy = (lambda v: self.H - v) if self.up else (lambda v: v)
        n = lambda v, d=0: (f"{v:.{d}f}".rstrip("0").rstrip(".") if d else f"{v:.0f}").replace("-0.", "-.").removeprefix("0") or "0"
        def group(layer):
            out, by = [], {}
            for l in self.leaves[layer]: by.setdefault(l[0], []).append(l)
            for col, ls in by.items():
                out.append(f'<g fill="{col}">' + "".join(
                    f'<use href="#a" transform="translate({x:.0f} {fy(y):.0f})rotate({round(r/6)*6})scale({n(round(s*w*20)/20,2)} {n(round(s*20)/20,2)})"/>'
                    for _, x, y, r, s, w in sorted(ls, key=lambda l: l[2])) + "</g>")
            return "".join(out)
        stems = "".join('<path stroke-width="%s" d="M%s"/>' % (n(w, 1), "L".join(f"{x:.0f} {fy(y):.0f}" for x, y in p[::2] + p[-1:]))
                        for w, p in self.stems)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.W}" height="{self.H}" viewBox="0 0 {self.W} {self.H}"><defs>{LEAF}</defs>{group("back")}'
                f'<g fill="none" stroke="#5d4a38" stroke-linecap="round" stroke-linejoin="round">{stems}</g>{group("mid")}{group("front")}</svg>')

def top():
    v = Ivy(11, 1500)
    #        x    y   lean  length size limit width
    for a in ((4, -14, .10, 1380, 25, 95, 3.4), (26, -14, .05, 860, 24, 120, 2.8), (52, -16, .12, 1080, 23, 150, 2.6),
              (88, -16, .10, 430, 22, 185, 2.2), (122, -16, .16, 610, 20, 210, 2.0), (160, -16, .12, 190, 19, 225, 1.7),
              (196, -16, .10, 270, 17, 236, 1.5), (228, -16, -.1, 80, 15, 244, 1.2)): v.runner(*a)
    return v

def bottom():
    v = Ivy(5, 620, up=True)
    for a in ((6, -14, .1, 540, 25, 90, 3.2), (40, -14, .1, 330, 24, 130, 2.6), (84, -16, .12, 210, 22, 180, 2.2),
              (132, -16, .1, 120, 20, 215, 1.8), (182, -16, .1, 60, 17, 238, 1.5)): v.runner(*a)
    return v

def fringe():
    """Along the top of the page, thinning out towards the menu.

    The CSS pins its right end to a fixed distance from the page centre, just short of the
    menu, so x here maps to a fixed place in the layout: the last 650px are above the text
    column, where it has to stay inside the 60px header."""
    L = 1700
    v = Ivy(23, 150, W=L, floor=lambda x: 58 if x > L - 660 else 58 + min(88, (L - 660 - x) * .3))
    g, x = v.rng, 10
    while x < L - 30:
        t = x / L                                   # 0 at the corner, 1 at the menu
        if math.sin(x / 71) + math.sin(x / 29 + 1) * .7 > -1.25 + 1.35 * t ** 2:   # grows in patches
            v.runner(x, -10, g.uniform(-.9, .9), g.uniform(24, 60) + g.random() ** 2 * 120 * (1 - t), 19 - 5 * t, 1e9, 1.6)
        x += g.uniform(15, 38) * (1 + 1.1 * t * t)
    return v

def right():
    """A smaller clump between the menu and the scrollbar: longest in the middle, touching neither."""
    v = Ivy(14, 330, W=330)
    for x, ang, n in ((44, .2, 30), (78, -.3, 60), (108, .1, 120), (140, .1, 215), (168, -.1, 150), (196, .15, 285), (226, 0, 130),
                      (252, .2, 80), (282, -.2, 40)): v.runner(x, -12, ang, n, 19, 1e9, 1.9)
    return v

def wall():
    # one cast-concrete panel: seams, tie holes with a lit lower lip
    hole = lambda x, y: (f'<circle cx="{x}" cy="{y}" r="5" fill="#000" opacity=".22"/>'
                         f'<path d="M{x-5} {y}a5 5 0 0 0 10 0" fill="none" stroke="#fff" opacity=".2"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="380" height="560" viewBox="0 0 380 560">'
            '<path d="M0 .5H380M379.5 0V560" stroke="#000" opacity=".2"/><path d="M0 1.5H380M.5 0V560" stroke="#fff" opacity=".07"/>'
            + "".join(hole(x, y) for x in (62, 318) for y in (92, 468)) +
            '</svg>')

if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent.parent / "static"
    import gzip
    (out / 'wall.svg').write_text(wall(), encoding='utf-8')
    for name, v in (("ivy-top", top()), ("ivy-bottom", bottom()), ("ivy-fringe", fringe()), ("ivy-right", right())):
        s = v.svg(); (out / f"{name}.svg").write_text(s, encoding="utf-8")
        print(name, len(s), "bytes,", len(gzip.compress(s.encode())), "gzipped,", sum(map(len, v.leaves.values())), "leaves")
