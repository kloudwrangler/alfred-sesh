#!/bin/bash
# Script Filter: ask before killing $session (set by the row chosen in list.sh).
# shellcheck disable=SC2154  # Alfred sets both variables
jq -n --arg name "$session" --arg windows "$session_windows" '{items: [{
  title: "Kill “\($name)”?",
  subtitle: "↩ Close \($windows) and stop anything running in it · esc to cancel",
  arg: $name
}]}'
