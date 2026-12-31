#!/bin/bash
# build.sh: rebuild every file. Needs python3 (numpy, scipy, Pillow, fonttools) and resvg + usvg 0.51 in bin/
set -e; cd "$(dirname "$0")"; mkdir -p out docs/files; F="--skip-system-fonts --use-fonts-dir fonts"; N=high-agency-quest-papercut
python3 src/poster2.py
bin/usvg $F out/poster.src.svg docs/files/$N.svg & bin/resvg $F -w 5475 out/poster.src.svg out/full300.png & wait
python3 src/finish.py out/full300.png docs/files
python3 src/og.py && bin/resvg $F out/og.svg docs/og.png
