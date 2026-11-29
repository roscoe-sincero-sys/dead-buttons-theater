"""Record each caption in its character's established series voice."""

import asyncio
from pathlib import Path
import subprocess

import edge_tts
import numpy as np

from story import BEATS, ROOT

CAST_VOICES = {
    'Brain': 'en-US-JennyNeural',
    'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural',
    'Kumar': 'en-IN-PrabhatNeural',
}
PACE = {'Brain': '+8%', 'Pinky': '+5%', 'Harry': '+6%', 'Kumar': '+4%'}
LINE_PACE = {'audit': '+1%', 'middle': '-4%', 'still': '-4%',
             'clean': '-6%', 'here': '-4%', 'boxes': '-5%'}
RATE = 24000


def prepare_audio(path):
    raw = subprocess.run(
        ['ffmpeg', '-v', 'error', '-nostdin', '-i', str(path), '-ac', '1',
         '-ar', str(RATE), '-f', 'f32le', '-'], check=True, capture_output=True,
    ).stdout
    data = np.frombuffer(raw, dtype='<f4').copy()
    active = np.flatnonzero(np.abs(data)>.009)
    if not len(active):
        raise ValueError(f'Empty recording in {path.name}')
    lo, hi = max(0, int(active[0])-700), min(len(data), int(active[-1])+1800)
    samples = data[lo:hi]
    voiced = samples[np.abs(samples)>.022]
    samples *= min(1.9, .150 / np.sqrt(np.mean(voiced**2)))
    samples *= min(1., .78/np.max(np.abs(samples)))
    samples[:96] *= np.linspace(0, 1, 96)
    samples[-144:] *= np.linspace(1, 0, 144)
    return samples


async def record_dialogue():
    folder = ROOT/'voices'
    folder.mkdir(exist_ok=True)
    limit = asyncio.Semaphore(4)

    async def cue(key, i, person, caption):
        path = folder/f'{key}_{i}.mp3'
        if not path.exists() or path.stat().st_size<500:
            temporary = path.with_suffix('.partial.mp3')
            text = caption.replace('’', "'").replace('2:26', 'two twenty-six')
            text = text.replace('2:34', 'two thirty-four')
            async with limit:
                for attempt in range(3):
                    try:
                        async with asyncio.timeout(26):
                            voice = edge_tts.Communicate(
                                text, CAST_VOICES[person],
                                rate=LINE_PACE.get(key, PACE[person]), pitch='+0Hz',
                                boundary='WordBoundary', connect_timeout=9, receive_timeout=17,
                            )
                            await voice.save(str(temporary))
                        if temporary.stat().st_size<500:
                            raise ValueError('Empty recording')
                        temporary.replace(path)
                        break
                    except Exception:
                        if attempt==2:
                            raise
                        await asyncio.sleep(.6*(attempt+1))
        print(f'Voiced {key}/{i} with {CAST_VOICES[person]}', flush=True)
        return (key, i), prepare_audio(path)

    clips = await asyncio.gather(*(
        cue(key,i,person,text) for key,person,line,_ in BEATS
        for i,text in enumerate(line.split(' | '))
    ))
    return dict(clips)
