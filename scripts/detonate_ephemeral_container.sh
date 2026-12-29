#!/bin/sh
set -eu
IMAGE="${1:-alpine:3.20}"
exec docker run --rm --read-only --network=none --cap-drop=ALL \
  --security-opt=no-new-privileges:true --pids-limit=64 --memory=256m \
  --tmpfs /tmp:rw,noexec,nosuid,size=32m "$IMAGE" /bin/sh -c 'id && uname -a'
