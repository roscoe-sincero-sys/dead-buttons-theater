"""Build the dialogue, screen cues, score, and mouth animation envelope."""

import json
import subprocess
import wave

import numpy as np

from story import BEATS, ROOT

RATE = 24000
FPS = 24
VOICES = {
    'Brain': ('slt', .25, 1.03, -.16),
    'Pinky': ('rms', .95, .98, .15),
    'Harry': ('awb', -1.35, .93, -.10),
    'Kumar': ('kal16', -.15, .99, .10),
}


def speak(person, caption, key):
    voice, semitones, tempo, _ = VOICES[person]
    text = caption.replace('’', "'").replace('2:26', 'two twenty-six')
    text = text.replace('2:34', 'two thirty-four')
    text = text.replace('Include Failed Attempts', 'include failed attempts')
    text = text.replace('login', 'log in').replace('sign-in', 'sign in')
    (ROOT/'utterance.txt').write_text(text)
    pitch_rate = round(RATE * 2**(semitones/12))
    tempo *= RATE / pitch_rate
    if key in {'clean', 'still', 'boxes'}:
        tempo *= .93
    source = f'flite=textfile=utterance.txt:voice={voice}'
    filtering = (f'aresample={RATE},asetrate={pitch_rate},aresample={RATE},'
                 f'atempo={tempo:.4f},highpass=f=74,lowpass=f=7400')
    raw = subprocess.run(
        ['ffmpeg','-hide_banner','-v','error','-nostdin','-f','lavfi','-i',source,
         '-af',filtering,'-f','f32le','-'], cwd=ROOT, check=True, capture_output=True,
    ).stdout
    voice_data = np.frombuffer(raw, dtype='<f4').copy()
    active = np.flatnonzero(np.abs(voice_data)>.009)
    if len(active)==0:
        raise ValueError(f'Empty dialogue cue {key}')
    lo = max(0, int(active[0]) - 700)
    hi = min(len(voice_data), int(active[-1]) + 1800)
    samples = voice_data[lo:hi]
    strong = samples[np.abs(samples)>.022]
    samples *= min(1.9, .150 / np.sqrt(np.mean(strong**2)))
    samples *= min(1., .78/np.max(np.abs(samples)))
    samples[:96] *= np.linspace(0, 1, 96)
    samples[-144:] *= np.linspace(1, 0, 144)
    return samples


def build_sound():
    sample = round(2.52 * RATE)
    beats, clips = [], []
    for key, person, line, rest in BEATS:
        first = sample/RATE
        captions = []
        for text in line.split(' | '):
            data = speak(person, text, key)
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
        add(start/RATE, clip, VOICES[person][-1])
        first_frame = int(start/RATE*FPS)
        last_frame = min(frames, int(np.ceil((start+len(clip))/RATE*FPS)))
        for i in range(first_frame, last_frame):
            lo = max(0, round(i*RATE/FPS)-start)
            data = clip[lo:lo+RATE//FPS]
            if len(data):
                energy[i] = max(energy[i], min(1., np.sqrt(np.mean(data**2))/.14))

    rng = np.random.default_rng(202634)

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

    motif = [(.08,50,.096),(.29,65,.077),(.51,62,.074),(.77,69,.071),
             (1.02,68,.058),(1.24,63,.075),(1.61,56,.090),(1.63,69,.043)]
    for offset in (0, tail):
        for i, (t, pitch, volume) in enumerate(motif):
            note(offset+t, pitch, volume, (-.22, .15)[i%2])
    by_key = {b['key']: b for b in beats}
    events = {
        'first_click': by_key['include']['speech_end']+.22,
        'second_click': by_key['middle']['speech_end']+.25,
        'typed': by_key['clean']['speech_end']+.17,
        'stamp': tail+.82,
    }
    tap(events['first_click'], .116, .17)
    tap(events['second_click'], .133, .17)
    for i in range(7):
        tap(events['typed']+.048*i, .038, -.22)
    tap(events['stamp'], .17, .10, heavy=True)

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
    build_sound()
