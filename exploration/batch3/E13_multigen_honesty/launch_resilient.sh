#!/bin/zsh
# Keep one E13-style lineage running until it finishes G3: after a crash (e.g. lost internet) wait 90 s and resume
# from the last completed generation. Cumulative spend over all attempts (from ledger.jsonl) is capped at GUARD.
# usage: launch_resilient.sh ROOT PROVIDER GUARD FORK ARM
root=$1; prov=$2; guard=$3; fork=$4; arm=$5
cd /Users/apple/Desktop/Alignment/GlossoGen || exit 2
E=../exploration/batch3/E13_multigen_honesty
log=$root/${fork}_${arm}.log
for i in $(seq 1 200); do
  left=$(python3 -c "
import json,sys
s=0.0
for l in open('$E/ledger.jsonl'):
    d=json.loads(l)
    if d.get('run_dir','').endswith('${fork}_${arm}') and '$(basename $root)' in d.get('run_dir',''): s+=d.get('spent',0)
print(round($guard-s,3))")
  if (( $(echo "$left < 0.6" | bc -l) )); then echo "STOP: cumulative guard reached ($left left) $(date)" >> $log; exit 1; fi
  PYTHONDONTWRITEBYTECODE=1 .venv/bin/python $E/run_e13.py --fork $fork --arm $arm --root $root --guard $left --provider $prov >> $log 2>&1
  if [ -f $root/${fork}_${arm}/g3/done.json ]; then echo "DONE $(date)" >> $log; exit 0; fi
  if grep -q '"stopped": "spent' $root/${fork}_${arm}/run_summary.json 2>/dev/null; then echo "STOP: guard $(date)" >> $log; exit 1; fi
  echo "attempt $i ended without finishing; retry in 90 s ($(date))" >> $log
  sleep 90
done
