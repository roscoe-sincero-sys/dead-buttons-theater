"""Render an episode from its bundled art, audio mix, and caption timings."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def run_script(script, *args):
    subprocess.run(
        [sys.executable, '-X', 'utf8', '-u', str(script), *map(str, args)],
        cwd=script.parent,
        check=True,
    )


def main():
    episodes = json.loads((ROOT / 'episodes.json').read_text(encoding='utf-8'))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('episode', nargs='?', help='Episode number, or 20-flite')
    parser.add_argument('--list', action='store_true', help='List the included episodes')
    parser.add_argument('--proof', action='store_true', help='Make a storyboard for the episode')
    parser.add_argument('--remix', action='store_true', help='Rebuild the audio and timings first')
    parser.add_argument('--out', type=Path, help='Path for the resulting MP4')
    args = parser.parse_args()
    if args.list:
        print('01  Click Better (reference video and artwork)')
        for key, project in episodes.items():
            print(f'{key:8} {project["title"]}')
        return
    if not args.episode:
        parser.error('Choose an episode number or use --list.')
    key = args.episode.zfill(2) if args.episode.isdigit() else args.episode
    if key == '01':
        parser.error('The Click Better reference video is in reference/Click_Better.')
    if key not in episodes:
        parser.error(f'Unknown episode {args.episode!r}. Use --list to see available projects.')
    if args.proof and args.out:
        parser.error('--out is for MP4s. --proof writes storyboard.jpg beside film.py.')
    if (args.remix or not args.proof) and not shutil.which('ffmpeg'):
        parser.error('FFmpeg is required. Install it and make ffmpeg available on PATH.')

    project = episodes[key]
    folder = ROOT / project['folder']
    if args.remix:
        (folder / 'voices').mkdir(exist_ok=True)
        run_script(folder / 'sound.py')
    if args.proof:
        run_script(folder / 'film.py', '--proof')
        print(folder / 'storyboard.jpg')
        return

    output = (args.out or ROOT / 'renders' / project['filename']).resolve()
    if output.suffix.lower() != '.mp4':
        parser.error('The output filename must end with .mp4.')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='dead_buttons_render_', dir=output.parent) as temp:
        draft = Path(temp) / output.name
        run_script(folder / 'film.py', '--out', draft)
        draft.replace(output)
    print(output)


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.returncode) from None
