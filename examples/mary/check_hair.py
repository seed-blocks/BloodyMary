"""Run with bm on PATH. Check the ponytail throughout a sequence of fast head dips."""
import json
from pathlib import Path
from subprocess import check_output
from tempfile import NamedTemporaryFile


def check():
    folder = Path(__file__).resolve().parent
    scene = json.loads((folder / 'mary.json').read_text())
    beats = ('bow', 'sit', 'cry')
    scene['duration'] = 24 * len(beats)
    scene['canvas']['fps'] = 30
    scene['actors'][0]['actions'] = [dict(type=name, start=24*i, duration=24)
                                    for i, name in enumerate(beats)]
    with NamedTemporaryFile(dir=folder, suffix='.json', mode='w') as trial:
        json.dump(scene, trial)
        trial.flush()
        poses = json.loads(check_output(['bm', 'pose', trial.name, '--frames', f'0:{scene["duration"]}']))
    for t, frame in enumerate(poses['frames']):
        bones = {b['id']: b for b in frame['actors'][0]['bones']}
        drop = bones['tail_4']['tip']['y'] - bones['tail_1']['start']['y']
        if drop <= 0:
            raise AssertionError(f'{beats[t//24]} frame {t}: ponytail tip is {-drop:.1f}px above the tie')


if __name__ == '__main__':
    check()
