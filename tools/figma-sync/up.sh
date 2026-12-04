#!/bin/bash
# usage: up.sh <dir> <pageId> uuid:file ...   POSTs each file to its Figma upload URL
dir=$1; page=$2; shift 2; ok=0; bad=0
for pair in "$@"; do u=${pair%%:*}; f=${pair#*:}
  code=$(curl -s -o /tmp/upr.txt -w "%{http_code}" -F "file=@$dir/$f;type=image/jpeg" "https://mcp.figma.com/mcp/upload/$u/submit?scaleMode=FILL&currentPageId=${page/:/%3A}")
  if [ "$code" = 200 ] && grep -q '"success":true' /tmp/upr.txt; then ok=$((ok+1)); else bad=$((bad+1)); echo "FAIL $f $code $(head -c 200 /tmp/upr.txt)"; fi
done; echo "ok=$ok bad=$bad"
