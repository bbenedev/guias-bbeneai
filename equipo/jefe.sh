#!/bin/bash
# Claude Opus da la orden y revisa. Solo puede usar mandar.sh y leer.
claude -p "$(cat jefe.md)" --model opus --setting-sources project --strict-mcp-config \
  --allowedTools "Bash(bash mandar.sh:*)" "Read" "$@" < /dev/null
