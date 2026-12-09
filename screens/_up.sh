#!/bin/bash
IFS='|' read -r f u <<< "$1"
[ "$f" = "DN-03" ] && exit 0
code=$(curl -sS -m 60 -o /dev/null -w "%{http_code}" -F "file=@$f.jpg;type=image/jpeg;filename=$f.jpg" "$u" 2>/dev/null)
echo "$code $f"
