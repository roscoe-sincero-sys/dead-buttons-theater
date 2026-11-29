# Dead Buttons Debugging Theater

This project contains editable builds of episodes 2–32, including both voice cuts of episode 20. The folders contain the dialogue, recorded voice takes, final WAV mixes, caption timings, artwork, and animation code. The episode index keeps the shared artwork and replay paths intact.

## Windows quick start

Extract the ZIP and open PowerShell in the `Dead_Buttons_Theater_Project` folder. Use 64-bit Python 3.12 and an FFmpeg build with `libx264` and AAC encoding. Make `ffmpeg.exe` available on `PATH`.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index --find-links .\vendor\windows-py312 -r requirements.txt
ffmpeg -version
.\.venv\Scripts\python.exe .\render_episode.py --list
.\.venv\Scripts\python.exe .\render_episode.py 32
```

The last command renders *The Test Email* to `renders/`. Pass a different episode number to render another one. The existing audio, fonts, and artwork support offline renders. `--proof` writes an episode’s storyboard. `--out` sets the MP4 path.

On Linux or macOS, create a Python 3.12 environment and install with `python -m pip install -r requirements.txt --find-links vendor/windows-py312`. Pip can obtain platform-specific wheels from PyPI.

## Edit or record dialogue

Each episode’s `story.py` contains its dialogue and pauses. `sound.py` lays out the clips and effects, then writes `mix.wav`, `timing.json`, and `energy.npy`. `film.py` uses those files to time animation and open captions.

The included Edge TTS 7.4.1 wheel is in `vendor/windows-py312/`, and its source archive is in `vendor/`. Generating new dialogue requires a connection to the speech service. The four recurring voices are

| Character | Edge TTS voice |
| --- | --- |
| Brain | `en-US-JennyNeural` |
| Pinky | `en-US-GuyNeural` |
| Harry | `en-GB-RyanNeural` |
| Kumar | `en-IN-PrabhatNeural` |

To rebuild the mix from the voice takes, run `render_episode.py 32 --remix` with the project Python. To record fresh takes after editing dialogue, move the episode’s `voices/` folder aside first. The remix command creates a fresh folder and passes the revised lines to Edge TTS. Keep the named episode folders together because they share character art and drawing code.

## Earlier cuts and replay

- Episode `20` is the cut with the recurring Edge TTS voices. Episode `20-flite` uses the first cut’s recorded mix. Remixing that cut requires FFmpeg’s `flite` audio filter.
- Episode 9 includes the replay frames and audio dependencies used in the finished cut. To regenerate its replay frames, render episode 8 and run `off_the_record/prep_replay.py`, or give it that episode’s MP4 with `--source`.
- *Click Better* is in `reference/Click_Better/` with its finished MP4, original reference image, and supplied dialogue transcript. Its editable render project is unavailable.

The packaged copies use relative paths for fonts and the episode 8 replay input. The font notices are in `fonts/`. The unmodified packages retain their upstream licenses.

