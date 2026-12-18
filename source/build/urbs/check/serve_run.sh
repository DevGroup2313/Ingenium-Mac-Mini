#!/bin/bash
# serve urbs/test1 on 8241 just for the length of one check command, then stop it
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/test1" && python3 -m http.server 8241 --bind 127.0.0.1 > "$ROOT/check/srv8241.log" 2>&1 &
SRV=$!
for i in $(seq 1 50); do curl -s -o /dev/null http://127.0.0.1:8241/ && break; sleep 0.1; done
cd "$ROOT/check" && "$@"
RC=$?
kill $SRV 2>/dev/null; wait $SRV 2>/dev/null
exit $RC
