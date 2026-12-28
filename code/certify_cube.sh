#!/bin/bash
# certify_cube.sh CUBE.cnf : kissat --unsat with binary DRAT proof, then drat-trim; one log line
set -u
c=$1; D=$(cd "$(dirname "$0")/.." && pwd); p=${c%.cnf}.drat
s=$(date +%s); r=$($D/tools/kissat/build/kissat -q --unsat $c $p | grep '^s '); e=$(date +%s)
sz=$(du -k $p | cut -f1)
s2=$(date +%s); out=$($D/tools/drat-trim/drat-trim $c $p -f 2>&1); rc=$?; out=$(echo "$out" | tr -d '\r'); e2=$(date +%s)
k="$(echo "$out" | grep -E '^s ' | head -1) rc=$rc"
echo "$(basename $c) sha=$(sha256sum $c | cut -c1-16) [$r] solve=$((e-s))s proofKB=$sz [drat-trim $k] check=$((e2-s2))s" >> $D/data/cube_cert.log
rm -f $p $c
