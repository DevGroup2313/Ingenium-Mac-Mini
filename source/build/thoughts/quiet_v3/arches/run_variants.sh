#!/bin/bash
# the three versions, by Night and by Day, each rendered only in the two arcades' windows of the valley's own scene
S=/tmp/claude-0/-home-user-Carpe-Diem-Gift/f64f15f9-a17b-5c43-ba45-c59f8db15518/scratchpad
cd $S/arch && export LAND_ASSETS=$S/assets
for v in ${VARIANTS:-rock shade walled}; do
  for d in night day; do
    t0=$(date +%s)
    if [ $d = day ]; then LAND_DAY=1 timeout 5400 python3 tools/arch_variants.py $v $S/arch/var/${v}_$d > $S/arch/var/${v}_$d.log 2>&1
    else timeout 5400 python3 tools/arch_variants.py $v $S/arch/var/${v}_$d > $S/arch/var/${v}_$d.log 2>&1; fi
    echo "$v $d: exit $? in $(( ($(date +%s) - t0) / 60 )) min; $(ls $S/arch/var/${v}_$d/*/channels.npz 2>/dev/null | wc -l) windows"
  done
done
echo "done $(date -u +%H:%M)"
