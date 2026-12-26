#!/bin/bash
# Connect to the chosen session and bring the terminal forward.
# Anything printed here is shown by Alfred as an error notification.
cd "$(dirname "$0")" && source ./env.sh
cd "$HOME" || exit 1

if ! output=$(sesh connect --switch "$1" 2>&1); then
  printf '%s' "$output" | tr -s '[:space:]' ' '
  exit 0
fi

output=$(open -a "$terminal_app" 2>&1) || printf '%s' "$output"
