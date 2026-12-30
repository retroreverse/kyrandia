"""Headless DOSBox Staging runner for the Worldgroup 2.00 DLL build (Borland C++ 4.52, TLINK 7.00).

    dos.py <workdir> <batch-file-in-workdir> [timeout]

Mounts  B: Borland C++ 4.52   P: Phar Lap 286 3.1
        S: Worldgroup 2.00 DOS dev kit, SRC   L: the same kit, DLIB (both extracted by prepare.py)
        M: this repository, SRC   C: workdir (cwd)
All but C: are read-only.  No window, no sound.  Nothing but the batch runs.
"""
import os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = Path.home().joinpath('agent/dedos/research/etele-wg2/toolchain')
MOUNTS = {'b': TOOLS / 'BC45', 'p': TOOLS / 'PHAR312', 's': HERE / 'sdk/SRC', 'l': HERE / 'sdk/DLIB',
          'm': Path(__file__).resolve().parents[1]}
CONF = "[sdl]\noutput=surface\n[dosbox]\nmemsize=32\n[cpu]\ncore=normal\ncpu_cycles=max\n[mixer]\nnosound=true\n"


def run(work, batch, timeout=600):
    work = Path(work).resolve()
    conf = work / 'dosbox.conf'
    conf.write_text(CONF)
    env = dict(os.environ, SDL_VIDEODRIVER='dummy', SDL_AUDIODRIVER='dummy')
    env.pop('DISPLAY', None); env.pop('WAYLAND_DISPLAY', None)
    for kind in ('CONFIG', 'STATE', 'CACHE', 'DATA'):
        q = work / ('xdg-' + kind.lower()); q.mkdir(exist_ok=True); env['XDG_' + kind + '_HOME'] = str(q)
    args = ['timeout', str(timeout), 'dosbox-staging', '-conf', str(conf), '-noprimaryconf']
    for d, p in MOUNTS.items():
        args += ['-c', f'mount {d} "{p}" -ro']
    args += ['-c', f'mount c "{work}"', '-c', 'c:', '-c', batch, '-c', 'exit']
    with (work / 'dosbox.log').open('w') as f:
        return subprocess.run(args, env=env, stdout=f, stderr=subprocess.STDOUT).returncode


if __name__ == '__main__':
    sys.exit(run(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 600))
