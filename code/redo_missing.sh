#!/bin/bash
# redo_missing.sh NEEDED LOG OUTDIR : regenerate and re-certify every proof job without a verified line
D=$(cd "$(dirname "$0")/.." && pwd); W=$3; mkdir -p $W
python3 $D/code/check_log.py $1 $2 | tail -n +2 > $W/missing.txt
cut -d_ -f1,2 $W/missing.txt | sort -u | sed 's/N\([0-9]*\)_K\([0-9]*\)/\1 \2/' > $W/redo_list.txt
$D/code/make_cubes.sh $W/redo_list.txt $W
for f in $W/N*.cnf; do b=$(basename $f .cnf); grep -qx "$b" $W/missing.txt || rm $f; done
rm -f $W/*.drat
ls -S $W/N*.cnf | xargs -P 4 -n 1 $D/code/certify_cube.sh
