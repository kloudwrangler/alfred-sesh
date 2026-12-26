# shellcheck shell=bash
# Alfred starts scripts with a bare PATH, so add the usual install locations.
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.local/bin:$HOME/go/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export LANG="en_US.UTF-8"
terminal_app="${terminal_app:-/Applications/Rex.app}"
