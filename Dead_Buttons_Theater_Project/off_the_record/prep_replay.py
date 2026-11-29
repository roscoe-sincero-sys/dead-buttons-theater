"""Take the on-screen portion of the three relevant shots from episode eight."""
import argparse
import json
import math
import subprocess
from pathlib import Path
from story import ROOT, REPLAY_KEYS

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source', type=Path,
    default=ROOT.parent / 'renders' / 'Dead_Buttons_08_Please_Click_Once.mp4')
source = parser.parse_args().source
if not source.is_file():
    parser.error('Render episode 08 first or pass its MP4 with --source.')
previous=json.loads((ROOT.parent/'one_click'/'timing.json').read_text())
scenes={b['key']:b for b in previous['beats']}
for shot,key in REPLAY_KEYS.items():
    scene=scenes[key];out=ROOT/'replay'/shot;out.mkdir(parents=True,exist_ok=True)
    frame_count=math.ceil((scene['end']-scene['start'])*24)+1
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',f"{scene['start']:.7f}",'-i',str(source),
                    '-an','-filter_threads','1','-vf','crop=1832:752:44:112,scale=1218:500:flags=lanczos',
                    '-frames:v',str(frame_count),'-q:v','3','-threads','1',str(out/'%04d.jpg')],check=True)
    print(shot,len(list(out.glob('*.jpg'))),'frames',flush=True)
