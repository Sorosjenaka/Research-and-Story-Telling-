"""render_tone_evolving_stems_longform.py
Mario Joos Gate-5 Dynamic Music Evolution Engine for 8-12 Minute Long-Form Videos.

Instead of looping 1 flat song for 2 minutes, renders 3 moods x 3 isolated 48kHz stereo sub-stems
(`base`, `mid`, `top`) via Playwright headless Chromium + Tone.js (STRICTLY ZERO Tone.Freeverb;
uses chained Tone.FeedbackDelay!) so the audio mixer can add/remove layers every 15-25 seconds!

Moods & Layers (9 seamless 48kHz stereo WAV loops):
  1. `pulse_curiosity` (96 BPM, D minor):
     - `base` : Warm FM Rhodes chords + soft atmosphere
     - `mid`  : Round triangle bassline + muted melodic pluck
     - `top`  : Crisp muted kick + rimshot + subtle hi-hat groove
  2. `dread_tension` (104 BPM, C minor):
     - `base` : Low ominous sub-drone + distant glass harmonics
     - `mid`  : Driving 16th-note dark arpeggio pulse
     - `top`  : Heartbeat double-kick + sharp bandpass clock ticks
  3. `cold_aftermath` (86 BPM, A minor / F major9):
     - `base` : Wide cinematic pad + soft Rhodes chords
     - `mid`  : Warm sub bass + poignant reflective bells
     - `top`  : Gentle resolving pulse kick + air shimmer

Usage:
  python 08_POV_MC_ATM_SPOV2_SYSTEM/scripts/render_tone_evolving_stems_longform.py \
      --out-dir ./audio_stems --tone-js ./node_modules/tone/build/Tone.js
"""
import argparse
import base64
import wave
from pathlib import Path
import numpy as np

SR = 48000

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><script src="TONE_JS_SRC"></script></head>
<body><script>
function encodeWavStereo(buffer) {
  const numCh = Math.min(2, buffer.numberOfChannels);
  const len = buffer.length;
  const sr = buffer.sampleRate;
  const ab = new ArrayBuffer(44 + len * numCh * 2);
  const v = new DataView(ab);
  const ws = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
  ws(0, 'RIFF'); v.setUint32(4, 36 + len * numCh * 2, true); ws(8, 'WAVE');
  ws(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true);
  v.setUint16(22, numCh, true); v.setUint32(24, sr, true);
  v.setUint32(28, sr * numCh * 2, true); v.setUint16(32, numCh * 2, true); v.setUint16(34, 16, true);
  ws(36, 'data'); v.setUint32(40, len * numCh * 2, true);
  const ch0 = buffer.getChannelData(0);
  const ch1 = numCh > 1 ? buffer.getChannelData(1) : ch0;
  let off = 44;
  for (let i = 0; i < len; i++) {
    let s0 = Math.max(-1, Math.min(1, ch0[i]));
    let s1 = Math.max(-1, Math.min(1, ch1[i]));
    v.setInt16(off, s0 < 0 ? s0 * 0x8000 : s0 * 0x7FFF, true); off += 2;
    if (numCh > 1) { v.setInt16(off, s1 < 0 ? s1 * 0x8000 : s1 * 0x7FFF, true); off += 2; }
  }
  let bin = '';
  const bytes = new Uint8Array(ab);
  for (let i = 0; i < bytes.length; i += 8192) {
    bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 8192));
  }
  return btoa(bin);
}

async function renderLayer(mood, layer) {
  let bpm = 96;
  if (mood === 'pulse_curiosity') bpm = 96;
  if (mood === 'dread_tension')   bpm = 104;
  if (mood === 'cold_aftermath')  bpm = 86;

  const beat = 60 / bpm;
  const cycleDur = 16 * beat;
  const totalDur = cycleDur * 2 + 0.4;

  const buf = await Tone.Offline(({ transport }) => {
    transport.bpm.value = bpm;
    const lim = new Tone.Limiter(-2.5).toDestination();
    const lpMaster = new Tone.Filter(3600, 'lowpass').connect(lim);
    // Stereo FeedbackDelay chain (STRICTLY ZERO Tone.Freeverb!)
    const dly1 = new Tone.FeedbackDelay({ delayTime: beat * 0.5, feedback: 0.34, wet: 0.28 }).connect(lpMaster);
    const dly2 = new Tone.FeedbackDelay({ delayTime: beat * 0.75, feedback: 0.24, wet: 0.22 }).connect(dly1);

    if (mood === 'pulse_curiosity') {
      const chords = [
        [0,  ['D3','F3','A3','C4'],  'D2'],
        [4,  ['Bb2','D3','F3','A3'], 'Bb1'],
        [8,  ['G2','Bb2','D3','F3'], 'G1'],
        [12, ['A2','C3','E3','G3'],  'A1'],
      ];
      const plucks = [[1.5,'A4'], [3.0,'F4'], [5.5,'A4'], [7.5,'G4'], [9.5,'F4'], [11.0,'D4'], [13.5,'E4'], [15.0,'C4']];

      if (layer === 'base') {
        const rhodes = new Tone.PolySynth(Tone.FMSynth, {
          harmonicity: 2, modulationIndex: 1.1,
          envelope: { attack: 0.03, decay: 0.9, sustain: 0.30, release: 1.1 }, volume: -11
        }).connect(dly2);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          chords.forEach(([b, ch]) => rhodes.triggerAttackRelease(ch, '2n.', t0 + b * beat));
        }
      } else if (layer === 'mid') {
        const bass = new Tone.MonoSynth({
          oscillator: { type: 'triangle' }, filter: { Q: 1.2, type: 'lowpass', frequency: 280 },
          envelope: { attack: 0.015, decay: 0.35, sustain: 0.35, release: 0.3 }, volume: -9
        }).connect(lpMaster);
        const pluck = new Tone.PolySynth(Tone.Synth, {
          oscillator: { type: 'sine' },
          envelope: { attack: 0.008, decay: 0.45, sustain: 0.04, release: 0.5 }, volume: -15
        }).connect(dly2);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          chords.forEach(([b, , bn]) => {
            bass.triggerAttackRelease(bn, '2n', t0 + b * beat);
            bass.triggerAttackRelease(bn, '8n', t0 + (b + 2.5) * beat);
          });
          plucks.forEach(([b, n]) => pluck.triggerAttackRelease(n, '8n', t0 + b * beat));
        }
      } else if (layer === 'top') {
        const kick = new Tone.MembraneSynth({
          pitchDecay: 0.05, octaves: 4, envelope: { attack: 0.002, decay: 0.22, sustain: 0.01, release: 0.15 }, volume: -10
        }).connect(lim);
        const rim = new Tone.MembraneSynth({
          pitchDecay: 0.008, octaves: 1.8, envelope: { attack: 0.001, decay: 0.035, sustain: 0, release: 0.03 }, volume: -16
        }).connect(dly1);
        const hat = new Tone.NoiseSynth({
          noise: { type: 'white' }, envelope: { attack: 0.001, decay: 0.035, sustain: 0, release: 0.01 }, volume: -23
        }).connect(new Tone.Filter(6500, 'highpass')).connect(lim);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          for (let b = 0; b < 16; b++) {
            if (b % 4 === 0) kick.triggerAttackRelease('D1', '8n', t0 + b * beat);
            if (b % 4 === 2) kick.triggerAttackRelease('D1', '8n', t0 + (b + 0.5) * beat);
            if (b % 2 === 1) rim.triggerAttackRelease('A4', '32n', t0 + b * beat);
            hat.triggerAttackRelease('32n', t0 + b * beat);
            hat.triggerAttackRelease('32n', t0 + (b + 0.5) * beat);
          }
        }
      }
    } else if (mood === 'dread_tension') {
      const arp = ['C2','G2','Eb2','C2', 'C2','G2','F2','Eb2', 'Ab1','Eb2','C2','Ab1', 'G1','D2','B1','G1'];
      const drones = [[0,'C1'], [8,'Ab0'], [12,'G0']];
      const pings = [[2,'G4'], [6,'Eb4'], [10,'C5'], [14,'B4']];

      if (layer === 'base') {
        const subDrone = new Tone.MonoSynth({
          oscillator: { type: 'sawtooth' }, filter: { Q: 2.2, type: 'lowpass', frequency: 230 },
          envelope: { attack: 0.14, decay: 0.4, sustain: 0.65, release: 0.5 }, volume: -10
        }).connect(lpMaster);
        const glass = new Tone.PolySynth(Tone.FMSynth, {
          harmonicity: 3, modulationIndex: 1.8, envelope: { attack: 0.01, decay: 0.65, sustain: 0.04, release: 0.8 }, volume: -16
        }).connect(dly2);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          drones.forEach(([b, n]) => subDrone.triggerAttackRelease(n, '2m', t0 + b * beat));
          pings.forEach(([b, n]) => glass.triggerAttackRelease(n, '4n', t0 + b * beat));
        }
      } else if (layer === 'mid') {
        const arpPulse = new Tone.MonoSynth({
          oscillator: { type: 'triangle' }, filter: { Q: 1.5, type: 'lowpass', frequency: 520 },
          envelope: { attack: 0.005, decay: 0.14, sustain: 0.04, release: 0.10 }, volume: -10
        }).connect(dly2);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          arp.forEach((n, i) => {
            arpPulse.triggerAttackRelease(n, '16n', t0 + i * beat);
            arpPulse.triggerAttackRelease(n, '16n', t0 + (i + 0.5) * beat);
          });
        }
      } else if (layer === 'top') {
        const heartKick = new Tone.MembraneSynth({
          pitchDecay: 0.07, octaves: 3.5, envelope: { attack: 0.003, decay: 0.25, sustain: 0, release: 0.18 }, volume: -9
        }).connect(lim);
        const tick = new Tone.NoiseSynth({
          noise: { type: 'pink' }, envelope: { attack: 0.001, decay: 0.02, sustain: 0, release: 0.01 }, volume: -19
        }).connect(new Tone.Filter(3800, 'bandpass')).connect(dly1);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          for (let b = 0; b < 16; b++) {
            tick.triggerAttackRelease('32n', t0 + (b + 0.25) * beat);
            if (b % 2 === 0) {
              heartKick.triggerAttackRelease('C1', '8n', t0 + b * beat);
              heartKick.triggerAttackRelease('C1', '16n', t0 + (b + 0.35) * beat);
            }
          }
        }
      }
    } else if (mood === 'cold_aftermath') {
      const chords = [
        [0,  ['A3','C4','E4','G4'],  'A1'],
        [4,  ['F3','A3','C4','E4'],  'F1'],
        [8,  ['D3','F3','A3','C4'],  'D1'],
        [12, ['E3','G3','B3','D4'],  'E1'],
      ];
      const melody = [[0,'E5'], [2,'C5'], [4,'A4'], [6,'G4'], [8,'F5'], [10,'E5'], [12,'B4'], [14,'C5']];

      if (layer === 'base') {
        const pad = new Tone.PolySynth(Tone.Synth, {
          oscillator: { type: 'sine' }, envelope: { attack: 0.45, decay: 0.6, sustain: 0.55, release: 1.2 }, volume: -13
        }).connect(dly2);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          chords.forEach(([b, ch]) => pad.triggerAttackRelease(ch, '1m', t0 + b * beat));
        }
      } else if (layer === 'mid') {
        const bass = new Tone.MonoSynth({
          oscillator: { type: 'sine' }, envelope: { attack: 0.03, decay: 0.4, sustain: 0.4, release: 0.4 }, volume: -10
        }).connect(lpMaster);
        const bells = new Tone.PolySynth(Tone.Synth, {
          oscillator: { type: 'triangle' }, envelope: { attack: 0.01, decay: 0.65, sustain: 0.04, release: 0.8 }, volume: -14
        }).connect(dly2);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          chords.forEach(([b, , bn]) => bass.triggerAttackRelease(bn, '1m', t0 + b * beat));
          melody.forEach(([b, n]) => bells.triggerAttackRelease(n, '4n', t0 + b * beat));
        }
      } else if (layer === 'top') {
        const softKick = new Tone.MembraneSynth({
          pitchDecay: 0.04, octaves: 3, envelope: { attack: 0.004, decay: 0.2, sustain: 0, release: 0.14 }, volume: -12
        }).connect(lim);
        for (let cyc = 0; cyc < 2; cyc++) {
          const t0 = cyc * cycleDur;
          for (let b = 0; b < 16; b += 2) softKick.triggerAttackRelease('A1', '8n', t0 + b * beat);
        }
      }
    }
  }, totalDur, 2, 48000);

  return { b64: encodeWavStereo(buf), cycleDur, sr: buf.sampleRate };
}
window.renderLayer = renderLayer;
</script></body></html>
"""


def render_evolving_stems(out_dir: Path, tone_js_uri: str):
    from playwright.sync_api import sync_playwright
    out_dir.mkdir(parents=True, exist_ok=True)
    html_p = out_dir / "_render_evolving_tone.html"
    html_p.write_text(HTML_TEMPLATE.replace("TONE_JS_SRC", tone_js_uri), encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--autoplay-policy=no-user-gesture-required"])
        page = browser.new_page()
        page.goto(html_p.as_uri())
        for mood in ("pulse_curiosity", "dread_tension", "cold_aftermath"):
            for layer in ("base", "mid", "top"):
                out_wav = out_dir / f"{mood}_{layer}.wav"
                res = page.evaluate(f"window.renderLayer('{mood}', '{layer}')")
                raw = base64.b64decode(res["b64"])
                tmp = out_dir / f"_{mood}_{layer}_2cyc.wav"
                tmp.write_bytes(raw)
                with wave.open(str(tmp), "rb") as wf:
                    sr, nch = wf.getframerate(), wf.getnchannels()
                    arr = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).reshape(-1, nch).astype(np.float32) / 32768.0
                cyc_n = int(round(res["cycleDur"] * sr))
                seg = arr[cyc_n:cyc_n * 2].copy()
                xf = int(0.018 * sr)
                if xf > 0 and len(seg) > xf * 2:
                    w = np.linspace(0.0, 1.0, xf)[:, None]
                    seg[:xf] = seg[:xf] * w + arr[cyc_n - xf:cyc_n] * (1.0 - w)
                pcm = np.clip(seg * 32767.0, -32768, 32767).astype(np.int16).tobytes()
                with wave.open(str(out_wav), "wb") as wf:
                    wf.setnchannels(nch)
                    wf.setsampwidth(2)
                    wf.setframerate(sr)
                    wf.writeframes(pcm)
                tmp.unlink(missing_ok=True)
                print(f"[STEM OK] {out_wav.name} ({len(seg)/sr:.2f}s 48kHz stereo loop)", flush=True)
        browser.close()
    html_p.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path, default=Path("./tone_evolving_stems"))
    ap.add_argument("--tone-js", type=Path, default=None, help="Path to local Tone.js bundle (recommended offline)")
    args = ap.parse_args()

    if args.tone_js and args.tone_js.exists():
        tone_src = args.tone_js.resolve().as_uri()
    else:
        tone_src = "https://cdn.jsdelivr.net/npm/tone@15.0.4/build/Tone.js"
    render_evolving_stems(args.out_dir.resolve(), tone_src)
    print("[MARIO JOOS EVOLVING STEMS DONE]", flush=True)


if __name__ == "__main__":
    main()
