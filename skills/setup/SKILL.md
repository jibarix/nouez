---
name: setup
description: Set up nouez after installing or updating the plugin - the waiter's allow rules, the status line, and the phone dispatcher (recommended). Run when the user types /nouez:setup.
disable-model-invocation: true
---

# Set up nouez

nouez runs from `${CLAUDE_PLUGIN_DATA}/app/server.py`, a copy the plugin keeps in one place across
updates. Below, `NOUEZ` stands for `PY -I "${CLAUDE_PLUGIN_DATA}/app/server.py"`, where `PY` is
the plugin's Python command, `${user_config.python}` (quoted if it has a space). On Windows, when
that is `py`, use `py -3`: in a virtual environment `py` alone runs the environment's Python. If
`${CLAUDE_PLUGIN_DATA}` wasn't filled in above, the folder is the one under
`~/.claude/plugins/data/` whose name starts with `nouez-`.

If that folder has no `app/server.py`, nouez's server hasn't started in Claude Code yet. Run
`PY -I "${CLAUDE_PLUGIN_ROOT}/server.py" doctor` (with `python3` for `PY` if `PY` isn't found),
pass on its line about the plugin's Python
command, and stop: setup goes on once the user has set it with `/plugin configure` and run
/reload-plugins.

On a system other than Windows there is no phone dispatcher: leave out every `dispatcher` command,
the Setup, Projects folder and Computer name questions, step 5 and the phone parts of step 6, and
say so in one line.

The user should have to type nothing in a terminal, and answer setup's choices in one box, plus the computer's name in a second one with the phone (a box holds four questions at most).

1. **Look first, change nothing.** Run `NOUEZ setup --dry-run`, `NOUEZ doctor` and
   `NOUEZ dispatcher status`. When no dispatcher is installed, also run
   `NOUEZ dispatcher setup --dry-run`: it gives the dispatcher's folder, whether the plugin is on
   there, and the folders that look like they hold the user's projects.
2. **Only if `setup --dry-run` says a clone of nouez is registered as `consultants` too:** ask the
   user whether to remove it. If it names environment variables the clone's registration sets, tell
   the user first that the plugin doesn't get them, and on their yes set each switch it names the
   same way before removing the clone, with `NOUEZ settings set NAME on` (or `off`). Any other
   variable it names goes in the user's own environment: say so. On a yes, run
   `claude mcp remove --scope user consultants`, then go on; step 4's `NOUEZ setup` takes the
   clone's waiter rules out of the user settings (backed up first). The clone's folder stays.
3. **One screen.** Above the question box, in a few short lines:
   - what setup changes in Claude Code's user settings (backed up first): the waiter's allow rules,
     which apply in every project and let a reply from a consultant nouez started come back into
     the Claude chat that asked; `/nouez:uninstall` takes them out;
   - with the phone: a dispatcher, a Remote Control session in its own folder that starts at each
     Windows sign-in, so the Claude app can open a session in any project, make a folder for a new
     one, and list and close sessions. What it grants: anyone signed in to their claude.ai account
     can open, resume and close Claude Code sessions on this computer (closing one loses its work);
     a quiet project inside a projects folder is trusted when opened, without a question. Without
     it, the phone reaches only Remote Control sessions the user starts at the computer. Setup may
     open one Claude Code window here, with Remote Control, for Claude Code's own questions; until
     setup closes it, that session has a project session's tools, consultants included. To undo:
     `/nouez:uninstall`, which stops the dispatcher and leaves its folder's settings;
   - if `dispatcher setup --dry-run` says the plugin isn't on in the dispatcher's folder (installed
     for one project only), the dispatcher would have none of nouez's tools: say so, and that
     `/plugin` can install nouez again "for you" (user scope) before the phone part.

   Then ask everything in one question box, leaving out the questions that don't apply:
   - **Setup:** "With the phone (recommended)" or "Consultants only". When a dispatcher is installed,
     ask instead whether to update it to this nouez, saying that this ends the chats it has open;
     the other answer is "Apply settings only; keep the dispatcher running".
   - **Status line**, only when they have none: nouez's passes Claude Code's usage to nouez; without
     it nouez can't see that usage.
   - **Auto-update**, only when the dry run says it is off and `setup --auto-update` turns it on: it
     then updates every plugin from that marketplace by itself, not only nouez, without a review
     step, so only for a marketplace they trust. When it says something else decides it (a policy, a
     variable, no entry for the marketplace), pass on what it says, with its steps.
   - **Projects folder**, only with the phone, none picked yet and the dry run listing at least one:
     up to three of the folders it lists (those holding the most projects), and "Choose later, from
     the phone". Name any others above the box, so the user can type one. The phone records trust
     only inside a picked folder.
   **Computer name**, only when they chose the phone (or to update the dispatcher), in a second
   question box after that one: what the Claude app should call this computer, so two computers
   with nouez can be told apart. Options: the name `dispatcher status` gives (keep it), then, when
   it is plain `dispatcher`, "dispatcher work" and "dispatcher home" as examples, or when it has a
   word, plain "dispatcher"; the user can type their own word. A word is letters, digits, spaces,
   `.`, `_` or `-`. With "Apply settings only; keep the dispatcher running", don't ask: the name
   applies only when the dispatcher is installed or updated. The name is the one nouez gives a new
   Remote Control session: when Claude Code reconnects the dispatcher to a session the app already
   lists, that session keeps its title until the user renames it in the app.
4. **Apply.** Run `NOUEZ setup`, with `--statusline` and `--auto-update` as they chose. It backs up
   the settings file and keeps a status line of the user's own.
5. **The phone**, when they chose it. Run `NOUEZ dispatcher setup`, with `--projects DIR` for a
   folder they picked (for an installed dispatcher, with the folder it was installed with, as
   `--folder`). Run it under the user's own settings. Only if it is refused (Claude Code's sandbox
   can refuse its change to the dispatcher folder's `.claude/settings.json`, and setup then says
   so), tell the user and offer to run it outside the sandbox on their yes (the shell tool's option
   for that). If it says the folder's CLAUDE.md was edited, show the user that note and offer its
   steps.
   If it says Claude Code isn't trusted in the dispatcher's folder yet, Claude Code's own trust
   question has to be answered once there, at the computer: a server started at sign-in has no one
   to answer it: open the setup window (below) first.
   Then, trusted or not before, run `NOUEZ dispatcher install` (for an installed one, with its
   folder), with `--label WORD` for a new computer name (the word after "dispatcher "), or
   `--no-label` to go back to plain `dispatcher`; without either it keeps its name. If it still says the folder isn't trusted, say so and offer to open the window again.
   Run `NOUEZ dispatcher status`; if it isn't connected yet, run it once more after about 20
   seconds. Still not connected: read the end of the `dispatcher-claude.log` it names, then open
   the setup window, whatever the log shows (Remote Control asks a question the first time it is
   used on an account, and the log may not show it yet), and check the status again. If the user declined a question, the phone can't work
   yet: say so, and offer `NOUEZ dispatcher uninstall` so nothing keeps retrying. Otherwise pass on
   what status says.

   **The setup window.** Open it with OpenClaudeSession (cwd the dispatcher's folder, open_untrusted
   true, a name no session has, such as `nouez-setup-` and the time as HHMMSS), and tell the user in
   one line: a Claude Code window opened on this computer (if ListClaudeSessions shows that session's
   window hidden, show it first with ShowClaudeWindow); answer its question about trusting the
   folder, and Remote Control's if it asks one, then say "done" here. When they do, close it: in
   ListClaudeSessions, the row with that name in the dispatcher's folder gives the pid for
   CloseClaudeSession. It has every nouez tool, so it shouldn't stay open. No such row means it has
   ended; if its window is still on the screen, ask the user to close it.
6. **Finish.** Report only what needs the user: doctor's problems and the notes they can act on,
   each with its fix. Give the setup guide's link that `NOUEZ setup` prints last. With the phone set
   up, tell them to open the dispatcher's session in the Claude app and ask "Which sessions are
   open?": its answer shows it all works. If the app still lists it under an earlier name, tell them
   to rename that session in the app to the name `dispatcher status` gives.
   After an update of nouez (not a first install), tell them to run /reload-plugins in this
   session, or start a new one: their other open sessions on the plugin then move to the new nouez
   by themselves, at their next nouez call made while nothing of nouez's runs there. If step 2
   removed a clone's registration, say that sessions opened before it still run the clone's nouez
   until each is reopened.
