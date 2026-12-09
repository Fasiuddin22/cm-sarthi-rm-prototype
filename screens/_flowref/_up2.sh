#!/bin/bash
IFS='|' read -r f u <<< "$1"
code=$(curl -sS -m 60 -o /dev/null -w "%{http_code}" -F "file=@$f;type=image/jpeg;filename=$f" "$u" 2>/dev/null)
echo "$code $f"
