#!/usr/bin/env python3
"""
Tunog Bridge: feeds the Tunog mixer page (https://agapay.dunong.org/sound/mixer/) with
  - per-channel audio levels from any mixer or interface with USB multitrack (Allen & Heath CQ, Zoom LiveTrak L-12/L-20,
    Tascam Model 12/16/24, Soundcraft Signature MTK, a Behringer UMC1820 on an analog mixer's direct outs, ...)
  - fader positions and mutes from the mixer over MIDI-over-TCP (Allen & Heath CQ protocol, port 51325)
It only READS. It never changes anything on the mixer. Nothing leaves the laptop: the page talks to this
program on localhost only.

Made by Dunong (https://dunong.org). Free to use and share.

Setup (once):
    python3 -m pip install sounddevice numpy websockets
Run:
    python3 tunog_bridge.py                      # auto-picks the input device with the most channels (the mixer)
    python3 tunog_bridge.py --device "CQ"        # pick a device by (part of) its name
    python3 tunog_bridge.py --cq 192.168.1.1     # also read faders from the CQ at this IP (see the mixer's Settings > Network)
    python3 tunog_bridge.py --list               # list audio input devices
    python3 tunog_bridge.py --demo               # fake 8 channels, for trying the page without a mixer
Then open https://agapay.dunong.org/sound/mixer/ in Chrome on the same laptop.
"""
import argparse, asyncio, json, math, socket, sys, threading, time

PORT = 51330          # local WebSocket port the Tunog page connects to
CQ_MIDI_PORT = 51325  # Allen & Heath MIDI over TCP/IP
BANDS = [(20, 60), (60, 150), (150, 400), (400, 1500), (1500, 5000), (5000, 16000)]
OCT = [math.log2(b / a) for a, b in BANDS]

# ---------------------------------------------------------------- audio analysis
class Analyzer:
    """Keeps the latest per-channel RMS (dBFS), peak (dBFS) and 6-band energies (dB per octave)."""
    def __init__(self, channels, sr):
        import numpy as np
        self.np = np; self.ch = channels; self.sr = sr
        self.latest = None; self.lock = threading.Lock(); self.frames = 0
        self.win = None; self.bins = None

    def _prep(self, n):
        np = self.np
        self.win = np.hanning(n).astype(np.float32)
        freqs = np.fft.rfftfreq(n, 1 / self.sr)
        self.bins = [np.where((freqs >= a) & (freqs < b))[0] for a, b in BANDS]

    def process(self, block):
        np = self.np
        n = block.shape[0]
        if self.win is None or len(self.win) != n: self._prep(n)
        x = block.astype(np.float32)
        rms = np.sqrt(np.mean(x * x, axis=0) + 1e-20)
        peak = np.max(np.abs(x), axis=0) + 1e-20
        spec = np.abs(np.fft.rfft(x * self.win[:, None], axis=0)) ** 2 / n
        out = []
        for c in range(x.shape[1]):
            bands = []
            for k, idx in enumerate(self.bins):
                p = float(spec[idx, c].sum()) + 1e-20
                bands.append(round(10 * math.log10(p / OCT[k]), 1))
            out.append({"i": c + 1, "rms": round(20 * math.log10(float(rms[c])), 1),
                        "peak": round(20 * math.log10(float(peak[c])), 1), "bands": bands})
        with self.lock:
            self.latest = out; self.frames += 1

    def snapshot(self):
        with self.lock:
            return self.latest

# ---------------------------------------------------------------- Allen & Heath CQ MIDI over TCP
# Levels are NRPN on MIDI channel 1: B0 63 MSB, B0 62 LSB, B0 06 VC, B0 26 VF. Value = VC*128+VF (14-bit).
# Linear-taper table from the CQ MIDI Protocol document (dB -> 14-bit value).
LEVEL_TABLE = [(-math.inf, 0), (-20, 0x2E * 128 + 0x40), (-10, 0x3E * 128), (0, 0x62 * 128), (5, 0x73 * 128 + 0x40), (10, 0x7F * 128 + 0x40)]
def value_to_db(v):
    if v <= 0: return None  # -inf
    pts = LEVEL_TABLE[1:]
    if v <= pts[0][1]:  # below -20 dB: extrapolate toward -inf as a straight line to -60 at value 0
        return round(-60 + (v / pts[0][1]) * 40, 1)
    for (d0, v0), (d1, v1) in zip(pts, pts[1:]):
        if v <= v1: return round(d0 + (v - v0) / (v1 - v0) * (d1 - d0), 1)
    return 10.0

# parameter addresses (MSB, LSB) -> key. Input channels, stereo inputs, FX returns, main, outputs, DCAs.
LEVEL_KEYS = {}
for i in range(16): LEVEL_KEYS[(0x40, i)] = f"ip{i+1}"
LEVEL_KEYS.update({(0x40, 0x18): "st1", (0x40, 0x1A): "st2", (0x40, 0x1C): "usb", (0x40, 0x1E): "bt"})
for i in range(4): LEVEL_KEYS[(0x40, 0x3C + i)] = f"fx{i+1}"
LEVEL_KEYS[(0x4F, 0x00)] = "lr"
for i in range(6): LEVEL_KEYS[(0x4F, 0x01 + i)] = f"out{i+1}"
for i in range(4): LEVEL_KEYS[(0x4F, 0x20 + i)] = f"dca{i+1}"
MUTE_KEYS = {}
for i in range(16): MUTE_KEYS[(0x00, i)] = f"ip{i+1}"
MUTE_KEYS.update({(0x00, 0x18): "st1", (0x00, 0x1A): "st2", (0x00, 0x1C): "usb", (0x00, 0x1E): "bt", (0x00, 0x44): "lr"})
for i in range(4): MUTE_KEYS[(0x00, 0x51 + i)] = f"fx{i+1}"
for i in range(6): MUTE_KEYS[(0x00, 0x45 + i)] = f"out{i+1}"
for i in range(4): MUTE_KEYS[(0x02, i)] = f"dca{i+1}"

class NrpnParser:
    """Feeds raw MIDI bytes; yields ('level', key, dB|None) and ('mute', key, bool)."""
    def __init__(self):
        self.msb = self.lsb = None; self.vc = None; self.status = None; self.buf = []
    def feed(self, data):
        events = []
        for b in data:
            if b & 0x80:
                self.status = b; self.buf = []
                continue
            if self.status is None or (self.status & 0xF0) != 0xB0:
                continue
            self.buf.append(b)
            if len(self.buf) == 2:
                cc, val = self.buf; self.buf = []
                if cc == 0x63: self.msb = val
                elif cc == 0x62: self.lsb = val
                elif cc == 0x06: self.vc = val
                elif cc == 0x26 and self.vc is not None and self.msb is not None:
                    key = (self.msb, self.lsb)
                    if key in LEVEL_KEYS: events.append(("level", LEVEL_KEYS[key], value_to_db(self.vc * 128 + val)))
                    elif key in MUTE_KEYS: events.append(("mute", MUTE_KEYS[key], val == 1))
                    self.vc = None
        return events

def get_request(msb, lsb):
    return bytes([0xB0, 0x63, msb, 0xB0, 0x62, lsb, 0xB0, 0x60, 0x7F])

class CqLink(threading.Thread):
    """Read-only link to the CQ: asks for every level and mute once, then listens for changes."""
    def __init__(self, host):
        super().__init__(daemon=True); self.host = host; self.levels = {}; self.mutes = {}
        self.connected = False; self.lock = threading.Lock()
    def run(self):
        while True:
            try:
                s = socket.create_connection((self.host, CQ_MIDI_PORT), timeout=5); s.settimeout(1.0)
                self.connected = True; print(f"[cq] connected to {self.host}:{CQ_MIDI_PORT}")
                for (msb, lsb) in list(LEVEL_KEYS) + list(MUTE_KEYS):
                    s.sendall(get_request(msb, lsb)); time.sleep(0.01)
                p = NrpnParser(); last_poll = time.time()
                while True:
                    try:
                        data = s.recv(4096)
                        if not data: break
                        for kind, key, val in p.feed(data):
                            with self.lock:
                                (self.levels if kind == "level" else self.mutes)[key] = val
                    except socket.timeout:
                        pass
                    if time.time() - last_poll > 10:  # re-ask every 10 s in case a change was missed
                        for (msb, lsb) in LEVEL_KEYS: s.sendall(get_request(msb, lsb))
                        last_poll = time.time()
            except Exception as e:
                print(f"[cq] {e}; retrying in 5 s")
            self.connected = False; time.sleep(5)
    def snapshot(self):
        with self.lock:
            return dict(self.levels), dict(self.mutes)

# ---------------------------------------------------------------- demo source
class DemoSource(threading.Thread):
    def __init__(self, analyzer):
        super().__init__(daemon=True); self.a = analyzer
    def run(self):
        import numpy as np
        sr = self.a.sr; n = sr // 10; t0 = 0
        while True:
            t = (np.arange(n) + t0) / sr; t0 += n
            chans = []
            for c in range(self.a.ch):
                f = [60, 200, 250, 110, 800, 3000, 1200, 5000][c % 8]
                amp = 0.05 + 0.15 * (0.5 + 0.5 * math.sin(t0 / sr / 3 + c))
                chans.append(amp * np.sin(2 * np.pi * f * t) + 0.01 * np.random.randn(n))
            self.a.process(np.stack(chans, axis=1)); time.sleep(0.1)

# ---------------------------------------------------------------- main
def pick_device(sd, name):
    """By name if given/found; otherwise the input device with the most channels (the mixer, not the built-in mic)."""
    devs = sd.query_devices()
    if name:
        for i, d in enumerate(devs):
            if d["max_input_channels"] > 0 and name.lower() in d["name"].lower():
                return i, d
    best = None
    for i, d in enumerate(devs):
        if d["max_input_channels"] >= 4 and (best is None or d["max_input_channels"] > devs[best]["max_input_channels"]):
            best = i
    return (best, devs[best]) if best is not None else (None, None)

async def serve(analyzer, cq, device_name):
    import websockets
    clients = set()
    async def handler(ws):
        clients.add(ws)
        try:
            async for _ in ws: pass   # the page sends nothing; the bridge is read-only
        finally:
            clients.discard(ws)
    async def broadcaster():
        while True:
            snap = analyzer.snapshot()
            levels, mutes = cq.snapshot() if cq else ({}, {})
            msg = json.dumps({"t": time.time(), "sr": analyzer.sr, "device": device_name, "ch": snap or [],
                              "faders": levels, "mutes": mutes, "cq": bool(cq and cq.connected), "v": 1})
            for ws in list(clients):
                try: await ws.send(msg)
                except Exception: clients.discard(ws)
            await asyncio.sleep(0.1)
    async with websockets.serve(handler, "127.0.0.1", PORT):
        print(f"[bridge] ready on ws://127.0.0.1:{PORT}  ->  open https://agapay.dunong.org/sound/mixer/ in Chrome")
        await broadcaster()

def main():
    ap = argparse.ArgumentParser(description="Tunog Bridge (read-only)")
    ap.add_argument("--device", default="", help="part of the audio input device name (default: the input with the most channels, e.g. CQ, L-12, Model 12, UMC1820)")
    ap.add_argument("--cq", default=None, help="IP address of the CQ for fader positions (MIDI over TCP)")
    ap.add_argument("--channels", type=int, default=0, help="number of channels to read (default: all)")
    ap.add_argument("--list", action="store_true"); ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()
    try:
        import numpy, websockets  # noqa
    except ImportError:
        print("Missing packages. Run:  python3 -m pip install sounddevice numpy websockets"); sys.exit(1)
    cq = CqLink(a.cq) if a.cq else None
    if cq: cq.start()
    if a.demo:
        an = Analyzer(8, 48000); DemoSource(an).start()
        asyncio.run(serve(an, cq, "Demo (8 fake channels)")); return
    try:
        import sounddevice as sd
    except ImportError:
        print("Missing package. Run:  python3 -m pip install sounddevice"); sys.exit(1)
    if a.list:
        for i, d in enumerate(sd.query_devices()):
            if d["max_input_channels"] > 0: print(f"{i:3d}  {d['name']}  ({d['max_input_channels']} in, {int(d['default_samplerate'])} Hz)")
        return
    idx, dev = pick_device(sd, a.device)
    if idx is None:
        print(f"No multichannel input device found{(' containing ' + repr(a.device)) if a.device else ''}. Is the mixer's USB cable connected? Use --list to see devices."); sys.exit(1)
    ch = a.channels or dev["max_input_channels"]; sr = int(dev["default_samplerate"]) or 48000
    an = Analyzer(ch, sr)
    def cb(indata, frames, t, status):
        if status: print("[audio]", status)
        an.process(indata.copy())
    print(f"[audio] {dev['name']}: {ch} channels at {sr} Hz")
    with sd.InputStream(device=idx, channels=ch, samplerate=sr, blocksize=sr // 10, dtype="float32", callback=cb):
        asyncio.run(serve(an, cq, dev["name"]))

if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: pass
