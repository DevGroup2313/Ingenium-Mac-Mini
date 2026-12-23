#!/bin/bash
# run a command; stop it if its memory (resident, with its children) passes LIMIT_MB (default 11000); report the peak
LIMIT=${LIMIT_MB:-11000}
"$@" &
P=$!
MAX=0
while kill -0 $P 2>/dev/null; do
  R=$(ps -o rss= --ppid $P -p $P 2>/dev/null | awk '{s+=$1} END {print int(s/1024)}')
  [ "${R:-0}" -gt "$MAX" ] && MAX=$R
  if [ "${R:-0}" -gt "$LIMIT" ]; then echo "GUARD: stopped at ${R} MB" >&2; pkill -TERM -P $P; kill -TERM $P; sleep 2; kill -KILL $P 2>/dev/null; wait $P; exit 99; fi
  sleep 1
done
wait $P; E=$?
echo "GUARD: peak ${MAX} MB" >&2
exit $E
