#!/bin/bash
# For N = 1..$1: the direct CNF (definition only, code/gen_cnf.py) is SAT at K = F(N) and UNSAT at
# K = F(N)+1, independently of the block lemma. Writes data/crosscheck_direct.log
D=$(cd "$(dirname "$0")/.." && pwd); T=${WORK:-/tmp/claude-0/s/257888475514/scratchpad}
: > $D/data/crosscheck_direct.log
for N in $(seq 1 $1); do F=$(awk -v n=$N '$1==n{print $2}' $D/data/known_110.txt)
  python3 $D/code/gen_cnf.py $N $F > $T/d1.cnf; a=$($D/tools/kissat/build/kissat -q $T/d1.cnf | grep '^s ')
  python3 $D/code/gen_cnf.py $N $((F+1)) > $T/d2.cnf; b=$($D/tools/kissat/build/kissat -q $T/d2.cnf | grep '^s ')
  echo "N=$N F=$F K=F: $a | K=F+1: $b" >> $D/data/crosscheck_direct.log; done
