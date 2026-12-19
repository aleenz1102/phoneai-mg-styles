#!/usr/bin/env python3
"""Mix Kokoro voice (assets/voice12.wav) over a soft synth pad -> demo out/audio.wav.
Pure stdlib (wave + math). Pad chords: Am F C G, gentle attack/release."""
import argparse, array, math, os, wave

def read_wav(path):
    with wave.open(path) as w:
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
        raw = w.readframes(n)
    a = array.array('h'); a.frombytes(raw)
    if ch == 2: a = array.array('h', [a[i] for i in range(0, len(a), 2)])
    return sr, a

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--voice', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--duration', type=float, default=11.5)
    ap.add_argument('--offset', type=float, default=0.3)
    args = ap.parse_args()
    sr, voice = read_wav(args.voice)
    total = int(sr * args.duration)
    out = array.array('h', bytes(2 * total))
    off = int(sr * args.offset)
    for i, s in enumerate(voice):
        j = off + i
        if j < total: out[j] = max(-32767, min(32767, int(s * 0.95)))
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66], [164.81, 196.0, 246.94]]
    seg = total // 4
    for i in range(total):
        ci = min(3, i // max(1, seg))
        t = i / sr
        local = (i - ci * seg) / sr
        env = min(1.0, local * 1.5) * min(1.0, max(0.0, (seg / sr - local)) * 1.5 + 0.2)
        fade_in = min(1.0, t / 0.8)
        fade_out = min(1.0, max(0.0, (args.duration - t) / 1.2))
        v = 0.0
        for f in chords[ci]:
            v += math.sin(2 * math.pi * f * t) * 0.045 + math.sin(4 * math.pi * f * t) * 0.014
        v += math.sin(2 * math.pi * chords[ci][0] * 0.5 * t) * 0.03
        pad = int(v * env * fade_in * fade_out * 32767)
        out[i] = max(-32767, min(32767, out[i] + pad))
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with wave.open(args.out, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out.tobytes())
    print(f"wrote {args.out} ({args.duration}s @ {sr}Hz)")

if __name__ == '__main__':
    main()
