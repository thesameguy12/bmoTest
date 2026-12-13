import math
import random
import pygame
import config

DARK = (20, 50, 45)


def _fit(img, size):
    w, h = img.get_size()
    scale = min(size[0] / w, size[1] / h)
    img = pygame.transform.smoothscale(img, (int(w * scale), int(h * scale)))
    surf = pygame.Surface(size)
    surf.fill(config.BG_COLOR)
    surf.blit(img, ((size[0] - img.get_width()) // 2, (size[1] - img.get_height()) // 2))
    return surf.convert()


def _placeholder(name, size):
    w, h = size
    frames = []
    for i in range(2):
        s = pygame.Surface(size)
        s.fill(config.BG_COLOR)
        bob = (int(h * 0.04) if i else 0) if name == "dancing" else 0
        ey = int(h * 0.38) - (int(h * 0.06) if name == "thinking" else 0) + bob
        ex, r = int(w * 0.17), int(h * (0.06 if name in ("listening", "surprised") else 0.045))
        for sign in (-1, 1):
            cx = w // 2 + sign * ex
            if (name == "idle" and i == 1) or name == "happy" or (name == "wink" and sign == 1):   # blink / closed eyes
                pygame.draw.line(s, DARK, (cx - r, ey), (cx + r, ey), 8)
            else:
                pygame.draw.circle(s, DARK, (cx, ey), r)
        my, mw = int(h * 0.58) + bob, int(w * 0.2)
        if name == "talking":
            mh = int(h * (0.12 if i == 0 else 0.04))
            pygame.draw.ellipse(s, DARK, (w // 2 - mw // 2, my, mw, mh))
        elif name in ("listening", "surprised"):
            pygame.draw.circle(s, DARK, (w // 2, my + int(h * 0.03)), int(h * 0.04))
        else:
            pygame.draw.arc(s, DARK, (w // 2 - mw // 2, my - int(h * 0.06), mw, int(h * 0.14)),
                            math.pi, 2 * math.pi, 8)
        if name == "dancing":                              # floating music notes
            for k, (nx, ny) in enumerate(((0.12, 0.3), (0.86, 0.22))):
                x, y = int(w * nx), int(h * (ny - 0.05 * ((i + k) % 2)))
                pygame.draw.circle(s, DARK, (x, y), 14)
                pygame.draw.line(s, DARK, (x + 13, y), (x + 13, y - 50), 5)
        frames.append(s.convert())
    return frames


# Placeholder looks for the idle-set images, by file name (without .png). Used until you add the real PNG.
# eyes: open / half / sleepy / closed / happy / big, or a (left, right) pair. look: (x, y) gaze shift.
FACES = {
    "idle":         dict(),
    "blink_half":   dict(eyes="half"),
    "blink_closed": dict(eyes="closed"),
    "look_left":    dict(look=(-1, 0)),
    "look_right":   dict(look=(1, 0)),
    "look_up":      dict(look=(0.3, -1), mouth="small"),
    "smile_big":    dict(eyes="happy", mouth="big"),
    "hum_1":        dict(eyes="happy", mouth="o", note=0),
    "hum_2":        dict(eyes="happy", mouth="o", note=1),
    "bored":        dict(eyes="half", look=(-0.7, 0), mouth="flat"),
    "curious":      dict(eyes=("open", "big"), mouth="small"),
    "sleepy":       dict(eyes="sleepy", mouth="flat"),
    "yawn_1":       dict(eyes="closed", mouth="yawn"),
    "yawn_2":       dict(eyes="sleepy", mouth="o"),
    "thinking_1":   dict(look=(-0.8, -1), mouth="side"),
    "thinking_2":   dict(look=(0.8, -1), mouth="side"),
    "thinking_3":   dict(eyes=("open", "half"), look=(0, -1), mouth="side"),
}


def _face(size, eyes="open", look=(0, 0), mouth="smile", note=None):
    w, h = size
    s = pygame.Surface(size)
    s.fill(config.BG_COLOR)
    if isinstance(eyes, str):
        eyes = (eyes, eyes)
    dx, dy = int(look[0] * w * 0.035), int(look[1] * h * 0.04)
    ey, ex, r = int(h * 0.38) + dy, int(w * 0.17), int(h * 0.045)
    for side, sign in zip(eyes, (-1, 1)):
        cx = w // 2 + sign * ex + dx
        if side == "closed":
            pygame.draw.line(s, DARK, (cx - r, ey), (cx + r, ey), 8)
        elif side == "happy":                                     # ^ ^
            pygame.draw.arc(s, DARK, (cx - r, ey - r // 2, 2 * r, 2 * r), 0, math.pi, 8)
        else:
            rr = int(r * 1.35) if side == "big" else r
            pygame.draw.circle(s, DARK, (cx, ey), rr)
            lid = {"half": 1.0, "sleepy": 1.4}.get(side)          # eyelid covers the top part
            if lid:
                pygame.draw.rect(s, config.BG_COLOR, (cx - rr - 2, ey - rr - 2, 2 * rr + 4, int(rr * lid) + 2))
    my, mw, mx = int(h * 0.58), int(w * 0.2), w // 2 + dx // 2
    if mouth == "smile":
        pygame.draw.arc(s, DARK, (mx - mw // 2, my - int(h * 0.06), mw, int(h * 0.14)), math.pi, 2 * math.pi, 8)
    elif mouth == "small":
        mw //= 2
        pygame.draw.arc(s, DARK, (mx - mw // 2, my - int(h * 0.03), mw, int(h * 0.08)), math.pi, 2 * math.pi, 7)
    elif mouth == "big":                                          # open D-shaped grin
        rect = pygame.Rect(mx - mw // 2, my - int(h * 0.08), mw, int(h * 0.16))
        pygame.draw.ellipse(s, DARK, rect)
        pygame.draw.rect(s, config.BG_COLOR, (rect.x - 2, rect.y - 2, rect.w + 4, rect.h // 2 + 2))
    elif mouth == "flat":
        pygame.draw.line(s, DARK, (mx - mw // 3, my + int(h * 0.02)), (mx + mw // 3, my + int(h * 0.02)), 8)
    elif mouth == "side":                                         # "hmm" mouth pushed to one side
        pygame.draw.line(s, DARK, (w // 2 + int(w * 0.02), my + int(h * 0.035)),
                         (w // 2 + int(w * 0.1), my + int(h * 0.01)), 8)
    elif mouth == "o":
        pygame.draw.circle(s, DARK, (mx, my + int(h * 0.03)), int(h * 0.025))
    elif mouth == "yawn":
        pygame.draw.ellipse(s, DARK, (mx - int(w * 0.05), my - int(h * 0.03), int(w * 0.1), int(h * 0.17)))
    if note is not None:                                          # little floating music note
        x, y = int(w * 0.8), int(h * (0.28 - 0.05 * note))
        pygame.draw.circle(s, DARK, (x, y), 12)
        pygame.draw.line(s, DARK, (x + 11, y), (x + 11, y - 42), 5)
    return s.convert()


def _cached_fit(path, size):
    """Big PNGs are slow to load on a weak PC, so the screen-sized version is saved in
    assets/.cache/<WxH>/ the first time and loaded from there afterwards."""
    small = path.parent / ".cache" / f"{size[0]}x{size[1]}" / path.name
    try:
        if small.exists() and small.stat().st_mtime >= path.stat().st_mtime:
            return pygame.image.load(str(small)).convert()
    except pygame.error:
        pass
    surf = _fit(pygame.image.load(str(path)).convert_alpha(), size)
    try:
        small.parent.mkdir(parents=True, exist_ok=True)
        pygame.image.save(surf, str(small))
    except (OSError, pygame.error):
        pass
    return surf


class Animation:
    def __init__(self, name, cfg, size, cache, missing):
        self.fps = cfg.get("fps", 4)
        self.loop = cfg.get("loop", True)
        self.weight = cfg.get("weight", 1.0)
        self.frames = [_load(fn, size, cache, missing) for fn in cfg.get("frames", [])]
        if not self.frames or None in self.frames:
            self.frames = _placeholder(name, size)

    @property
    def duration(self):
        return len(self.frames) / self.fps


def _load(fn, size, cache, missing):
    """Load an image once (frames can repeat). Missing -> drawn FACES placeholder, else None."""
    if fn not in cache:
        path, stem = config.ASSETS_DIR / fn, fn.rsplit(".", 1)[0]
        if path.exists():
            cache[fn] = _cached_fit(path, size)
        else:
            missing.add(fn)
            cache[fn] = _face(size, **FACES[stem]) if stem in FACES else None
            if cache[fn] is None and stem.rsplit("_", 1)[0] in ("happy", "surprised", "wink", "listening",
                                                                "thinking", "talking", "dancing"):
                i = int(stem.rsplit("_", 1)[1]) - 1 if stem[-1].isdigit() else 0
                cache[fn] = _placeholder(stem.rsplit("_", 1)[0], size)[min(i, 1)]
    return cache[fn]


class Animator:
    def __init__(self, size):
        cfgs = dict(config.ANIMATIONS)
        for n in ("happy", "surprised", "wink"):      # tap faces; draw happy_1.png ... to replace the placeholders
            cfgs.setdefault(n, {"frames": [f"{n}_1.png", f"{n}_2.png"], "fps": 2, "loop": True})
        cache, missing = {}, set()
        self.anims = {n: Animation(n, c, size, cache, missing) for n, c in cfgs.items()}
        self.idle_anims = {n: Animation(n, dict(c, loop=False), size, cache, missing)
                           for n, c in getattr(config, "IDLE_ANIMS", {}).items()}
        if missing:
            print(f"[animations] {len(missing)} image(s) missing in assets/, using drawn placeholders: "
                  + ", ".join(sorted(missing)))
        self.blink_range = getattr(config, "BLINK_INTERVAL", (2.5, 7.0))
        self.idle_range = getattr(config, "IDLE_ANIM_INTERVAL", (8.0, 20.0))
        self.double_blink = getattr(config, "DOUBLE_BLINK_CHANCE", 0.2)
        self.current, self.t = "idle", 0.0
        self._reset_idle()

    def _reset_idle(self):
        self.extra, self.et = None, 0.0                     # one-shot playing on top of the idle face
        self.blink_in = random.uniform(*self.blink_range)
        self.idle_in = random.uniform(*self.idle_range)

    def set(self, name):
        if name != self.current and name in self.anims:
            self.current, self.t = name, 0.0
            self._reset_idle()

    def update(self, dt):
        self.t += dt
        if self.current != "idle":
            return
        if self.extra is not None:
            self.et += dt
            if self.et >= self.extra.duration:
                self.extra = None
            return
        self.blink_in -= dt
        self.idle_in -= dt
        if self.idle_in <= 0 and self.idle_anims:
            names = list(self.idle_anims)
            pick = random.choices(names, weights=[self.idle_anims[n].weight for n in names])[0]
            self.extra, self.et = self.idle_anims[pick], 0.0
            self.idle_in = random.uniform(*self.idle_range)
            self.blink_in = max(self.blink_in, 1.0)          # don't blink right as it ends
        elif self.blink_in <= 0 and "blink" in self.anims:
            self.extra, self.et = self.anims["blink"], 0.0
            double = random.random() < self.double_blink
            self.blink_in = 0.15 if double else random.uniform(*self.blink_range)   # counts down after it ends

    def frame(self):
        if self.extra is not None:
            a = self.extra
            return a.frames[min(int(self.et * a.fps), len(a.frames) - 1)]
        a = self.anims[self.current]
        i = int(self.t * a.fps)
        i = i % len(a.frames) if a.loop else min(i, len(a.frames) - 1)
        return a.frames[i]
