---
name: uninstall
description: Remove what nouez's setup added outside the plugin - the phone dispatcher, the waiter's allow rules and nouez's status line - before uninstalling the plugin. Run when the user types /nouez:uninstall.
disable-model-invocation: true
---

# Remove nouez's setup

`NOUEZ` stands for `PY -I "${CLAUDE_PLUGIN_DATA}/app/server.py"`, where `PY` is the plugin's
Python command, `${user_config.python}` (quoted if it has a space); on Windows, when that is `py`,
use `py -3`. If `${CLAUDE_PLUGIN_DATA}` wasn't filled in above, the folder is the one under
`~/.claude/plugins/data/` whose name starts with `nouez-`.

1. On Windows only (elsewhere there is no dispatcher): run `NOUEZ dispatcher status`. If a phone dispatcher is installed, say that removing it ends the
   chats it has open, then run `NOUEZ dispatcher uninstall --dry-run`, show it, and on a yes run
   `NOUEZ dispatcher uninstall`. The dispatcher's folder and its CLAUDE.md stay.
2. Run `NOUEZ setup --remove --dry-run` and show the user what it would take out of Claude Code's
   user settings: the waiter's allow rules, a status line that runs this nouez, and the
   marketplace's auto-update when `setup --auto-update` turned it on, nothing else. On
   a yes, run `NOUEZ setup --remove`. It backs up the settings file first. If that file still has
   a `UserPromptSubmit` hook running nouez's `server.py hook` (from nouez before 0.33), offer to
   remove that entry; on a yes, copy the file beside it first and take out only that entry,
   keeping every other hook.
3. Tell the user the last step is theirs to choose: `claude plugin uninstall <the plugin's id>` in
   a terminal (the id is `nouez@` and the marketplace's name, as `claude plugin list` shows it),
   which may also delete the plugin's data folder (the copy nouez ran from). nouez's
   settings, cache and usage log stay, in `%LOCALAPPDATA%\nouez` on Windows, elsewhere in
   `$XDG_CACHE_HOME/nouez` or `~/.cache/nouez`; say so. Offer to run the uninstall;
   run it only on a yes.
