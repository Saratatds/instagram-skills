# Play mp4 clips inside a PIL frame, reading sequentially (cheap for forward rendering).
import cv2
from PIL import Image

class Clip:
    def __init__(self, path, width=None, rgba=False):
        self.path, self.width = path, width
        c = cv2.VideoCapture(path); self.fps = c.get(cv2.CAP_PROP_FPS) or 30; self.n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); c.release()
        self.dur = self.n / self.fps; self.cap = None; self.pos = -1; self.last = None

    def _open(self):
        if self.cap: self.cap.release()
        self.cap = cv2.VideoCapture(self.path); self.pos = -1

    def frame(self, t, loop=False, speed=1.0):
        """frame at clip-time t seconds (clamped to the last frame unless loop)"""
        i = int(max(0, t) * speed * self.fps)
        i = i % self.n if loop else min(i, self.n - 1)
        if self.cap is None or i < self.pos: self._open()
        while self.pos < i:
            ok, f = self.cap.read()
            if not ok: break
            self.pos += 1; self.last = f
        if self.last is None: self._open(); ok, self.last = self.cap.read(); self.pos = 0
        im = Image.fromarray(cv2.cvtColor(self.last, cv2.COLOR_BGR2RGB))
        if self.width: im = im.resize((self.width, int(im.height * self.width / im.width)), Image.BILINEAR)
        return im
