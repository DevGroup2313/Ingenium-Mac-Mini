#!/bin/bash
# serve urbs/test2 on 8242 for one check command
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/test2" && python3 -m http.server 8242 --bind 127.0.0.1 > "$ROOT/check/srv8242.log" 2>&1 &
SRV=$!
for i in $(seq 1 50); do curl -s -o /dev/null http://127.0.0.1:8242/ && break; sleep 0.1; done
cd "$ROOT/check" && "$@"
RC=$?
kill $SRV 2>/dev/null; wait $SRV 2>/dev/null
exit $RC
