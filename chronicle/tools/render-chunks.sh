#!/bin/bash
# Record a painted level from the Chronicle player as an MP4, in 10-second chunks, 3 at a time; finished chunks are kept,
# so a rerun after a container restart only redoes what is missing. Run from chronicle/ after `npm run build`:
#   tools/render-chunks.sh <level id> <end seconds> <outdir>     -> <outdir>/k###/frames.mp4 (silent; join + mux the song after)
LEVEL=$1; END=$2; OUT=$3; mkdir -p $OUT; STEP=10; JOBS=${JOBS:-3}
chunk() { local a=$1 b=$2 d=$OUT/k$(printf %03d $1)
  [ -f $d/done ] && return; rm -rf $d
  PIPE=1 NO_SERVER=1 LEVEL=$LEVEL node tools/pshot.cjs $d video $a $b 30 1920 1080 > $d.log 2>&1 && touch $d/done && echo "chunk $a-$b ok" || echo "chunk $a-$b FAILED"; }
export -f chunk; export OUT LEVEL
python3 -c "import math;e=$END;[print(a, min(a+$STEP, e)) for a in range(0, math.ceil(e), $STEP)]" | xargs -P $JOBS -L 1 bash -c 'chunk $0 $1'
echo "$(ls $OUT/*/done | wc -l) chunks done"
