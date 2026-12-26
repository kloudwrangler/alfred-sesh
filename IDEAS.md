# Ideas

Possible additions to the Sesh workflow. Nothing here is built yet, and the sesh commands listed
haven't been tested against Rex.

**Today (0.1.0):** list sessions, filter by name or alias, connect, bring the terminal forward, kill
a running session with ⌘Return. Alfred caches the list for 30 seconds, then reloads it in the background.

## Next

- [ ] **Jump to the last session.** A hotkey to flip between two sessions without opening the list.
      Uses `sesh last`; check that it works from outside a terminal.
- [ ] **Hotkey for the list.** Open the picker without typing `sesh`.
- [ ] **Open any folder as a session.** An Alfred Universal Action on folders selected in Finder or
      Alfred. Uses `sesh connect --switch <path>`.

## Later

- [ ] **More actions on a row.** ⌥Return opens the folder in Finder, ⌘C copies its path. Local
      sessions only: paths on remote Rex hosts don't exist on this Mac.
- [ ] **Refresh.** A way to skip Alfred's 30-second cache when the list is out of date. sesh's
      `--no-cache` doesn't help: it already lists running sessions live.
- [ ] **Window search.** A second keyword, such as `seshw`, to list every window and jump to it.
      `sesh list --json` already includes window names (`TmuxWindows`), and `sesh window connect`
      does the jump. Only useful if Rex tabs are named; unnamed ones look like `Window 8ee2377c`.
- [ ] **New sessions from Alfred.** `sesh mkdir <path>` for a new project folder, or
      `sesh clone <repo>` for a repo URL on the clipboard.

## Probably not

- **Worktrees from a link.** `sesh worktree connect --clipboard` opens the worktree for an issue or
  PR link. Raycast's version is built around GitHub, so check Bitbucket and Jira support first.
- **Separate views** for running sessions, configs and folders. Typing a few letters already
  narrows the list.

## References

- [sesh](https://github.com/joshmedeski/sesh)
- [Raycast extension](https://www.raycast.com/joshmedeski/sesh), the model for most of these
- [sesh-alfred](https://github.com/ntawileh/sesh-alfred), the earlier tmux-only Alfred workflow
