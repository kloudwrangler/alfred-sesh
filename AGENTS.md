# Agent guide

An Alfred workflow that lists, opens and kills [sesh](https://github.com/joshmedeski/sesh) sessions.
It's bash and `jq`, packaged by a Python script that uses only the standard library. sesh talks to
the multiplexer (Rex, tmux); this workflow only talks to sesh.

`README.md` covers usage and releases. `IDEAS.md` lists planned features and their known catches.

## Layout

| Path | Purpose |
| --- | --- |
| `build.py` | Defines the whole workflow: objects, connections, settings, version. Packages it |
| `workflow/scripts/env.sh` | Sets `PATH` and defaults. Sourced by scripts that call sesh |
| `workflow/scripts/list.sh` | Script Filter: prints sessions as Alfred JSON |
| `workflow/scripts/connect.sh` | Connects to the session in `$1`, then opens the terminal app |
| `workflow/scripts/confirm-kill.sh` | Script Filter: asks before killing `$session` |
| `workflow/scripts/kill.sh` | Kills the session in `$1`, then clears Alfred's cached list |
| `workflow/info.plist`, `dist/` | Generated and ignored by git. Never edit them |

```text
list ── Return ──> connect ──────────────────> notify on error
  └── ⌘Return ──> confirm-kill ──> kill ────> notify on error
```

## Add a feature

1. **Try the sesh command first**, with the bare environment Alfred uses. `sesh <command> --help`
   shows what your version supports:

   ```sh
   env -i HOME="$HOME" PATH=/opt/homebrew/bin:/usr/bin:/bin sesh list --json | jq '.[0]'
   ```

2. **Write the script** in `workflow/scripts` and make it executable, or the packaged copy won't run.
3. **Connect it in `build.py`:** add a UID constant, an entry in `objects` (`script_action()` covers
   Run Script objects), a `link()` in `connections`, and a position in `uidata`.
4. **For another action on a session row**, add a key to `mods` in `list.sh` and a `link()` from
   `LIST` with that key's modifier. `CMD` and the kill action are the example to copy.
5. **Update the docs:** the README's key table, and remove the idea from `IDEAS.md`.

Alfred's object format isn't documented. For a new object type, build one in Alfred's editor and copy
its fields from that workflow's `info.plist` instead of guessing.

## Rules

- **Keep existing UIDs and the bundle ID.** Alfred uses them to recognise the workflow on update.
- **Report errors by printing them.** In action scripts, any output becomes an error notification, so
  print nothing on success. In Script Filters, return an item with `valid: false`.
- **Judge sesh by its exit code.** It also writes harmless notices to stderr.
- **Clear the cached list after removing a session**, as `kill.sh` does. Alfred keeps it for 30 seconds.
- **Confirm before anything destructive.**
- **Quote session names.** They can contain spaces, `@` and `/`.
- **Keep personal details out of the repo**, including real session names, hosts and paths. It's public.

## Things that aren't obvious

- `Src` is `"tmux"` for every running session, even in Rex.
- Sessions on remote Rex hosts look like `name@host`, and their `Path` may not exist on this Mac.
- Listing takes about 0.6s with remote hosts, nearly all of it spent asking Rex. sesh's own cache and
  `--no-cache` make no real difference.
- Items have no `uid`, so Alfred keeps sesh's order. Adding one makes Alfred reorder them.

## Test

There's no automated test suite. Run these from the repo root:

```sh
shellcheck -x -P SCRIPTDIR workflow/scripts/*.sh
./build.py && plutil -lint workflow/info.plist
env -i HOME="$HOME" PATH=/usr/bin:/bin workflow/scripts/list.sh | jq '.items[0]'
env -i HOME="$HOME" PATH=/usr/bin:/bin workflow/scripts/connect.sh no-such-session  # prints an error
```

- **Don't kill or switch to the user's sessions.** Connecting changes what's on their screen. Test
  killing on a session you made: `rex new throwaway`, then `workflow/scripts/kill.sh throwaway`.
- **Alfred itself needs a person.** Run `open dist/Sesh.alfredworkflow`, ask the user to import it and
  try the feature, and say what you couldn't test.

Only commit, push or tag when asked. Pushing a `v*` tag publishes a public release.
