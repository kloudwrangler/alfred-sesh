#!/bin/bash
# Kill the confirmed session.
# Anything printed here is shown by Alfred as an error notification.
cd "$(dirname "$0")" && source ./env.sh

[ -n "$1" ] || exit 0
if ! output=$(sesh kill -- "$1" 2>&1); then
  printf '%s' "$output" | tr -s '[:space:]' ' '
fi

# Reloading the workflow drops Alfred's cached list, so the dead session doesn't linger in it.
# Skipped when run outside Alfred.
if [ -n "$alfred_workflow_bundleid" ]; then
  osascript -e 'on run argv' \
    -e 'tell application id "com.runningwithcrayons.Alfred" to reload workflow (item 1 of argv)' \
    -e 'end run' "$alfred_workflow_bundleid" >/dev/null 2>&1
fi
exit 0
