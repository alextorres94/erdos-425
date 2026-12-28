#!/bin/bash
# make_cubes.sh LIST OUTDIR : for each "N K" line of LIST write the reduced CNF (code/gen_reduced_cnf2.py)
# and, for N >= 90, its 256 cubes on the ratio variables z_r of the 8 smallest ratios (code/cubes_z.py)
D=$(cd "$(dirname "$0")/.." && pwd); W=$2; mkdir -p $W
while read N K; do
  python3 $D/code/gen_reduced_cnf2.py $N $K zmap > $W/base_$N.cnf 2> $W/z_$N.txt
  if [ $N -ge 90 ]; then python3 $D/code/cubes_z.py $W/base_$N.cnf $W/z_$N.txt 8 $W/N${N}_K$K > /dev/null; rm $W/base_$N.cnf
  else mv $W/base_$N.cnf $W/N${N}_K${K}_full.cnf; fi
done < $1
