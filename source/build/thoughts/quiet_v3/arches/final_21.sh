#!/bin/bash
# the three versions set into the valley, then preview 21 (four choices, by Day and by Night), tested
S=/tmp/claude-0/-home-user-Carpe-Diem-Gift/f64f15f9-a17b-5c43-ba45-c59f8db15518/scratchpad
cd $S/arch
for v in shade walled; do
  rm -rf $S/arch/lands_$v $S/arch/lands_${v}_export
  timeout 900 python3 tools/variants_compose.py $v $S/arch/var/${v}_night $S/arch/var/${v}_day $S/fall_fix/r17 arcades.json $S/arch/lands_$v 2>&1 | tail -1
done
CQ=${CQ:-76} FQ=${FQ:-70} python3 tools/valley_arches21.py $S/previews_31/21_valley_arches_three_live.html \
  "Rock, no lamps=$S/arch/lands_rock" "Shade, like the small arches=$S/arch/lands_shade" "Walled in with stone=$S/arch/lands_walled" "As in the apps now=$S/fall_fix/r17"
timeout 300 node tools/shot21.js file://$S/previews_31/21_valley_arches_three_live.html $S/arch/.work 2>&1 | tail -1
