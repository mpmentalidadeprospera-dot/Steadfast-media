#!/bin/bash
cd /home/claude/steadfast
for e in tc_ep08_alone tc_ep09_statue tc_ep10_drafts tc_ep11_letters tc_ep12_plates tc_ep13_saturdays; do
  if [ -f /home/claude/steadfast/out/$e.mp4 ]; then continue; fi
  echo "== $e $(date +%T)"
  python3 lightpaint_encode.py $e /home/claude/steadfast/out/$e.mp4 /home/claude/steadfast/out/$e.wav 2>&1 | tail -2
done
echo ALLDONE $(date +%T)
