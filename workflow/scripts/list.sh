#!/bin/bash
# Script Filter: print sesh sessions as Alfred JSON. Alfred does the filtering.
cd "$(dirname "$0")" && source ./env.sh

# message() needs jq, so this one is written by hand.
command -v jq >/dev/null || {
  echo '{"items": [{"title": "jq is not installed", "subtitle": "brew install jq", "valid": false}]}'
  exit 0
}

message() {
  jq -n --arg t "$1" --arg s "$2" '{items: [{title: $t, subtitle: $s, valid: false}]}'
  exit 0
}

command -v sesh >/dev/null || message "sesh isn't installed" "brew install joshmedeski/sesh/sesh"

# Only the exit code signals failure: sesh also writes harmless notices to stderr.
sessions=$(sesh list --json --hide-duplicates 2>/dev/null) ||
  message "Couldn't list sessions" "Run 'sesh list --json' in a terminal to see why"

# No uid on the items, so Alfred keeps sesh's own order (recent sessions first).
# Alfred caches the result: asking remote Rex hosts takes about 0.6s. After 30 seconds it shows
# the old list and reloads in the background. Error messages above are never cached.
#
# sesh reports running sessions as Src "tmux" whichever multiplexer is in use.
jq --arg home "$HOME" --arg app "$terminal_app" '
  def tilde: if . == $home or startswith($home + "/") then "~" + .[($home | length):] else . end;
  def windows: "\(.Windows) window\(if .Windows == 1 then "" else "s" end)";
  def details:
    if .Src == "tmux" then
      [ (if .Attached > 0 then "Attached" else "Running" end),
        windows ]
    elif .Src == "zoxide" then []
    else [.Src] end;
  def icon:
    if .Src == "tmux" then {type: "fileicon", path: $app}
    elif (.Path // "") != "" then {type: "fileicon", path: .Path}
    else {path: "icon.png"} end;

  (. // []) | map({
    title: ((if (.Icon // "") != "" then .Icon + " " else "" end) + .Name),
    subtitle: (details + [(.Path // "") | tilde | select(. != "")] | join(" · ")),
    arg: .Name,
    autocomplete: .Name,
    match: ([.Name, (.Name | gsub("[^\\p{L}\\p{N}]+"; " ")), (.Alias // "")] | join(" ")),
    icon: icon,
    mods: {cmd: (
      if .Src == "tmux" then
        {arg: "", subtitle: "Kill this session…", variables: {session: .Name, session_windows: windows}}
      else {valid: false, subtitle: "Only running sessions can be killed"} end
    )}
  })
  | if length == 0 then [{title: "No sessions found", valid: false}] else . end
  | {cache: {seconds: 30, loosereload: true}, items: .}
' <<<"$sessions"
