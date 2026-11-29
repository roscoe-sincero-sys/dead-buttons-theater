"""Build the dialogue, screen cues, score, and mouth animation envelope."""

import asyncio
import json
import wave

import numpy as np

from edge_voices import record_dialogue
from story import BEATS, ROOT

RATE = 24000
FPS = 24
PAN = {'Brain': -.16, 'Pinky': .15, 'Harry': -.10, 'Kumar': .10}


def build_sound(recorded):
    sample = round(2.52 * RATE)
    beats, clips = [], []
    for key, person, line, rest in BEATS:
        first = sample/RATE
        captions = []
        for i, text in enumerate(line.split(' | ')):
            data = recorded[(key,i)]
            clips.append((sample, person, data))
            start = sample/RATE
            sample += len(data)
            end = sample/RATE
            captions.append([start, end+.14, text])
            sample += round(.14*RATE)
        sample += round(rest*RATE)
        beats.append(dict(key=key, person=person, start=first, speech_end=end,
                          end=sample/RATE, captions=captions))
        print('Voiced', key, flush=True)

    tail = sample/RATE
    frames = int(np.ceil((tail+3.50)*FPS))
    total = frames/FPS
    mix = np.zeros((round(total*RATE),2), dtype=np.float32)
    energy = np.zeros(frames)

    def add(at, data, pan=0):
        p = round(at*RATE)
        data = data[:len(mix)-p]
        mix[p:p+len(data),0] += data*(1-pan*.5)
        mix[p:p+len(data),1] += data*(1+pan*.5)

    for start, person, clip in clips:
        add(start/RATE, clip, PAN[person])
        first_frame = int(start/RATE*FPS)
        last_frame = min(frames, int(np.ceil((start+len(clip))/RATE*FPS)))
        for i in range(first_frame, last_frame):
            lo = max(0, round(i*RATE/FPS)-start)
            data = clip[lo:lo+RATE//FPS]
            if len(data):
                energy[i] = max(energy[i], min(1., np.sqrt(np.mean(data**2))/.14))

    rng = np.random.default_rng(22_200_201)

    def tap(at, level, pan=0, heavy=False):
        t = np.arange(round(.14*RATE))/RATE
        data = (rng.normal(0, .29, len(t)) + np.sin(2*np.pi*1080*t)) * np.exp(-220*t)
        data += np.sin(2*np.pi*(103 if heavy else 660)*t)*np.exp(-76*t)*.55
        add(at, level*data, pan)

    def note(at, midi, loud, pan=0):
        t = np.arange(round(.68*RATE))/RATE
        phase = 2*np.pi*440*2**((midi-69)/12)*t
        data = (np.sin(phase)+.28*np.sin(2*phase+.1)+.21*np.sin(3*phase)) * np.exp(-t*6.5)
        data *= np.minimum(t/.006, 1)
        data[-360:] *= np.linspace(1, 0, 360)
        add(at, loud*data, pan)

    motif = [(.08,47,.092),(.25,59,.077),(.47,62,.071),(.69,66,.073),
             (.93,65,.059),(1.20,61,.076),(1.58,54,.096),(1.61,66,.050)]
    for offset in (0, tail):
        for i, (t, pitch, volume) in enumerate(motif):
            note(offset+t, pitch, volume, (-.22, .15)[i%2])
    by_key = {b['key']: b for b in beats}
    events = {
        'cancel_click': by_key['time']['speech_end']+.24,
        'footer_click': by_key['remove']['speech_end']+.23,
        'send': by_key['delivered']['speech_end']+.20,
        'book': by_key['slots']['speech_end']+.22,
        'stamp': tail+.81,
    }
    tap(events['cancel_click'], .125, .16)
    tap(events['footer_click'], .111, .16)
    for off, pitch, volume in ((0,69,.066), (.15,74,.052)):
        note(events['send']+off,pitch,volume,-.15)
    tap(events['book'], .103, -.16)
    tap(events['stamp'], .160, .10, heavy=True)

    with wave.open(str(ROOT/'mix.wav'), 'wb') as out:
        out.setnchannels(2)
        out.setsampwidth(2)
        out.setframerate(RATE)
        out.writeframes((np.clip(mix,-.97,.97)*32767).astype('<i2').tobytes())
    np.save(ROOT/'energy.npy',energy)
    (ROOT/'timing.json').write_text(json.dumps(dict(beats=beats, events=events, total=total,
                                                   frames=frames, fps=FPS), indent=1))
    print('Mixed', round(total,2), 'seconds', flush=True)


if __name__=='__main__':
    build_sound(asyncio.run(record_dialogue()))
