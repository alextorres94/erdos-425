#!/bin/bash
# make_lrat.sh CUBE.cnf : kissat DRAT proof -> drat-trim LRAT (-L) -> lrat-check.  Writes CUBE.lrat.
# The cube CNFs come from code/make_cubes.sh; their SHA-256 prefixes are in data/cube_cert.log.
# The LRAT file can also be checked with the verified checker cake_lpr (cakeml.org).
set -eu
D=$(cd "$(dirname "$0")/.." && pwd); c=$1; b=${c%.cnf}
$D/tools/kissat/build/kissat -q --unsat "$c" "$b.drat" | grep '^s '
$D/tools/drat-trim/drat-trim "$c" "$b.drat" -L "$b.lrat" -t 200000 | tr '\r' '\n' | grep '^s '
rm -f "$b.drat"
$D/tools/drat-trim/lrat-check "$c" "$b.lrat" | grep -i verified
echo "$(basename $c) cnf_sha256=$(sha256sum "$c" | cut -c1-16) lrat_sha256=$(sha256sum "$b.lrat" | cut -c1-16) lrat_MB=$(du -m "$b.lrat" | cut -f1)"
