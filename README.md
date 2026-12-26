# Sesh for Alfred

Switch between [sesh](https://github.com/joshmedeski/sesh) sessions from
[Alfred](https://www.alfredapp.com). Developed with Rex; sesh's other multiplexers, such as tmux,
should work too but haven't been tested.

## Install

1. Install sesh: `brew install joshmedeski/sesh/sesh`
2. Download `Sesh.alfredworkflow` from the
   [latest release](https://github.com/kloudwrangler/alfred-sesh/releases/latest) and open it.
3. Choose your terminal app when Alfred asks. The default is Rex.

You need:

- Alfred 5.5 or later with the Powerpack
- A recent sesh (developed against 2.39)
- `jq`, which recent versions of macOS include. Otherwise, `brew install jq`

To use Rex, set `multiplexer = "rex"` in `~/.config/sesh/sesh.toml`.

## Use

Type `sesh`, then part of a session's name or alias.

| Key | Action |
| --- | --- |
| Return | Connect to the session, creating it if needed, and bring your terminal forward |
| ⌘Return | Kill a running session, after asking you to confirm |

You can change the keyword and terminal app in the workflow's configuration.

Alfred caches the list for 30 seconds, then shows the old one while it reloads, so a session you just
opened or closed elsewhere can take a moment to update.

## Develop

Run `./build.py`, then open `dist/Sesh.alfredworkflow` to import your build. The scripts are in
`workflow/scripts`, and `build.py` defines everything else in the workflow. Changes made in Alfred's
editor aren't copied back.

To release, update `VERSION` in `build.py`, commit, and push a matching tag such as `v0.1.0`. GitHub
Actions builds the workflow and attaches it to a release.

## License

[MIT](LICENSE)
