# nouez

A Claude Code plugin for Windows. It lets you:

- **Open your projects from your phone.** Use the Claude app to open, resume, list and close Claude Code sessions on your computer.
- **Get a second opinion.** Claude can ask Codex or Antigravity to check a plan or review a change, or Codex to hunt a bug.
- **Hand off coding.** Ask Claude to have Codex or Antigravity write the code. Claude can also hand code to OpenCode on its own, then test and review it.
- **See your usage.** One screen shows how much of your subscriptions is left, where they report it.

## Requirements

- Windows, with [Python](https://www.python.org/downloads/windows/) 3.9 or later from python.org. `py -3 --version` should work in a terminal.
- [Git](https://git-scm.com/downloads/win), which Claude Code uses to download the plugin.
- [Claude Code](https://code.claude.com/docs/en/quickstart) 2.1.296 or later, signed in with a claude.ai account. Older versions cut nouez's instructions to Claude short ([the limit](https://code.claude.com/docs/en/mcp#for-mcp-server-authors) was 2,048 characters before 2.1.296, and nouez's run to 2,668 with all three CLIs installed). Check with `claude --version`. For a native install, run `claude update`; for a WinGet install, `winget upgrade Anthropic.ClaudeCode`.
- For the phone: the Claude app on the same account, and a plan with [Remote Control](https://code.claude.com/docs/en/remote-control#requirements) (on Team and Enterprise plans, an Owner turns it on). The computer must be on, awake and signed in to Windows.
- For second opinions: [Codex](https://learn.chatgpt.com/docs/codex/cli) or [Antigravity](https://antigravity.google/docs/cli-getting-started), installed and signed in.
- For writing code, use either of those CLIs or [OpenCode](https://opencode.ai), installed and set up. The phone needs none of the three.

## Install

1. In a Claude Code session, type:

   ```
   /plugin install nouez --marketplace jibarix/nouez
   ```

   Confirm the marketplace, and choose to install it for you (user scope), so the phone gets nouez too. If `/nouez:setup` isn't offered afterwards, type `/reload-plugins`.
2. Type `/nouez:setup`. It shows what it would change and asks its questions on one screen: with the phone or consultants only, a status line if you have none, plugin auto-update, and your projects folder; with the phone, a second question names this computer in the Claude app.
3. With the phone, setup may open a Claude Code window once, for Claude Code's question about trusting the dispatcher's folder (and Remote Control's first-time question). Answer it there and say "done". Setup then makes the dispatcher start each time you sign in to Windows.
4. In the Claude app, open the session on `dispatcher` (or the name you gave this computer, such as `dispatcher work`) and ask "Which sessions are open?"

To remove nouez, run `/nouez:uninstall`, then uninstall it in `/plugin`.

## From your phone

For a few fixed folders, the Claude desktop app may be enough: while it is open, it lets your phone start sessions in folders you added at the computer. The dispatcher also opens other projects, trusts folders inside your projects folders, reopens old conversations and closes stuck sessions.

In the Claude app, start a session on `dispatcher`, the name your computer shows up under (`dispatcher work`, say, when you named it in setup or renamed its session in the Claude app: with nouez on two computers, each shows under its own name, and a session you open runs on the computer you picked). The first time, it offers to set up the phone and the folders that hold your projects. Then ask:

> Which projects do I have?

> Open a session in one of them.

> Which sessions are open? Close the stuck one.

To keep the session windows off the computer's screen, ask Claude in a project session (not the dispatcher) to turn on nouez's `hide_windows` setting. Sessions opened after that run without a visible window. Ask *"show the window of ..."* to see one, and *"hide it"* to put it away; the session keeps running either way.

Each project opens as its own session in the app. A project outside your projects folders that you haven't trusted yet may need you at the computer, to answer Claude Code's trust question. For a git worktree, trust can go to its main checkout. Anyone signed in to your claude.ai account can do this too. See [Security](#security).

## Consultants

In a project session, ask:

> Before you commit, ask a consultant to look for bugs.

> Ask Codex to check this plan.

> Have Codex implement the fix.

> Have Gemini 4 Neon write the tests.

Codex and Antigravity start read-only by default. Claude is instructed to use one for writing only when you ask that provider to write. Your reviewer stays read-only and the writer has its own conversation.

nouez also tells Claude to consult on its own: before commits that change behavior, on big design choices, on bugs it can't explain and for research. With OpenCode installed, it also tells Claude it may hand off coding. To turn both off, ask Claude to turn on nouez's `no_auto_consult` setting, then start a new session.

| Consultant | Can do |
|---|---|
| Codex | Read files, run read-only commands and open web pages. A separate writer can edit a new checkout even before Codex trusts it. Explicit read-only settings still apply. |
| Antigravity | Read files and search the web. A separate writer can edit files and run commands under your agy permissions. |
| OpenCode | Write files and run commands, under your own OpenCode settings |

## Configuration

Ask Claude to show or change nouez's settings.

### Usage and model scores

nouez sees Claude Code's usage through the status line that `/nouez:setup` adds. If you have your own PowerShell status line, read its input once, pass it to nouez, then use the same `$raw` for your own line. Put the command `/nouez:setup` shows you after the `&`:

```powershell
$raw = [Console]::In.ReadToEnd()
$raw | & py -3 -I "C:/path/to/server.py" statusline --quiet
$data = $raw | ConvertFrom-Json   # your own status line starts from here
```

nouez ships the list it picks models from. In 0.50.0 the first Codex pick for reviews and writing is GPT-6.3 Astra at high effort. It needs [Codex 0.177.0 or later](https://github.com/openai/codex/blob/rust-v0.177.3/codex-rs/models-manager/models.json#L4-L79). Ask Claude to check the budget to see which model nouez would pick for your task.

To also see live scores from [Artificial Analysis](https://artificialanalysis.ai), set `ARTIFICIAL_ANALYSIS_API_KEY` (a free key) as a Windows user environment variable.

### Updates

`/nouez:setup` can turn on auto-update. Claude Code then updates every plugin from this marketplace, without a review step. To update by hand:

```sh
claude plugin marketplace update nouez
claude plugin update nouez@nouez
```

Then run `/reload-plugins`. If you use the phone, also run `/nouez:setup`, so the dispatcher gets the new version; this ends its open chats. Changes are in the [release notes](https://github.com/jibarix/nouez/releases).

### From a clone

Use the plugin or a clone, not both.

```sh
git clone https://github.com/jibarix/nouez.git
claude mcp add --scope user consultants -- py -3 "C:/path/to/nouez/server.py"
py -3 "C:/path/to/nouez/server.py" allow-rule
py -3 "C:/path/to/nouez/server.py" dispatcher setup
py -3 "C:/path/to/nouez/server.py" doctor
```

Add the rules `allow-rule` prints to `permissions.allow` in `~/.claude/settings.json`. `dispatcher setup` prints the next steps for the phone.

## Tools

| Tool | What it does |
|---|---|
| `StartConsultant` | Start a consultant for a project, or reuse one |
| `SendConsultantMessage` | Send a question, a change to review or a task to implement |
| `GetConsultantReply` | Read its reply |
| `GetConsultantHistory` | List its recent turns |
| `ListConsultants` | List consultants |
| `StopConsultant` | Stop one |
| `ConsultantBudget` | Show usage and suggest a consultant |
| `OpenClaudeSession` | Open a Claude Code session on the computer |
| `ListClaudeSessions` | List running sessions |
| `CloseClaudeSession` | Close one |
| `ShowClaudeWindow` | Show or hide one's window (Windows) |
| `ListProjects` | List project folders |
| `TrustProject` | Record your trust in a project folder, or your yes to files it imports from outside |
| `NouezStatus` | Short status of everything |
| `ComputerStatus` | The computer's CPU, memory, GPU and battery now (Windows) |
| `SpokenReplies` | Read a session's replies aloud on the computer, or stop (Windows) |
| `OpenStatusScreen` | Open the status screen on the computer |
| `CloseStatusScreen` | Close it (dispatcher only) |
| `NouezSettings` | Show or change nouez's settings |
| `RestoreClaudeConfig` | Find trust and MCP servers lost from Claude Code's settings, and bring back trust. MCP servers come back only at the computer |
| `PhoneSetup` | Set up the phone (dispatcher only) |

## Security

To report a problem, see [SECURITY.md](SECURITY.md).

### What leaves your computer

nouez sends no telemetry. The web requests it makes itself:

| To | Why |
|---|---|
| GitHub | Check for a new release. `NOUEZ_NO_UPDATE_CHECK=1` turns it off |
| Artificial Analysis | Model scores, only if you set a key; it sends the key |
| GitHub and Hugging Face | The spoken replies voice: five pinned files, once, the first time you turn spoken replies on, following HTTPS redirects to their download sites; no key or sign-in. Pocket TTS then runs on your computer with your Windows permissions |

The tools you installed send the rest:

- **Codex** sends messages, and what it reads, to OpenAI, or to the provider set in your Codex settings. **Antigravity** sends them to Google. **OpenCode** sends them to the provider chosen for that message, or the one in your OpenCode settings. Claude can request reviews and OpenCode work on its own.
- All three can read files on your computer, secrets included. Codex and Antigravity can search the web, Codex can open web pages, and OpenCode can do what its settings allow. Text in a file or on a web page can try to trick them into sending file text out this way.
- When Claude asks Antigravity for a review with nouez's `revision` option, the text of your uncommitted changes goes along by default, if nouez can save it and it is small enough and UTF-8. That includes deleted lines, new files you haven't added to git and, when Claude compares with another branch, the net changes of your commits since then. Some new files are left out because their names look like secrets. Changes to files git already tracks are not checked that way, so a tracked `.env` can be sent.
- nouez also asks Codex, Antigravity and Claude Code about your usage, models or sign-in. While the status screen is open, it asks Codex and Antigravity for your usage about once a minute.
- Phone sessions, and what nouez's tools return, go through Anthropic.

### What it can do

- **Read-only consultants.** Codex runs commands in its read-only sandbox with add-ons off. Antigravity has deny rules for writing, commands, MCP tools and URL actions. Those rules leave its `schedule` tool available.
- **Writers.** When Codex defaults to read-only in a new folder, nouez asks for writes to the project and temporary folders on the writer's turn, without sandbox network access. This request requires a Windows sandbox on Windows. Starting a writer and sending it work leave your Codex settings and trust list unchanged, except that Codex can record a new project as trusted when only an administrator's managed policy permits the writing. Wider access stays in effect, and explicit read-only settings and managed restrictions still apply when a writer starts. A writer can retain access it was granted even after you change the default to read-only. Stop it and start a new one to use the current defaults. Codex add-ons can act outside that sandbox. Antigravity and OpenCode use your own CLI permissions, which can allow edits, commands and access outside the project. No writer can answer interactive approval prompts. The instruction to wait for your request is guidance to Claude. The tools enforce separate roles and message kinds, and do not verify what you asked Claude.
- **Git:** nouez runs git to save your changes for a review and to compare your project before and after OpenCode works. Git can then run filters set up in your git settings.
- **The phone:** anyone signed in to your claude.ai account can use the dispatcher to open, resume, show, hide and close Claude Code sessions on your computer. Closing one ends its running work. They can also make project folders and add projects folders, even your whole home folder after a warning, unless you installed the dispatcher with `--no-projects`.
- **Spoken replies:** when you turn them on for a session (from the phone or at the computer), each reply it finishes is read aloud on the computer's speakers, so anyone near it hears it. The voice is Kyutai's [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) (its `jane` voice), which nouez downloads the first time you turn them on (about 76 MB, pinned files checked against their SHA-256; see [What leaves your computer](#what-leaves-your-computer)); where it can't run, Windows' Zira voice reads instead. Windows only. The plugin's one hook runs after every reply of every session, in the background; it only checks a file and stops while no session has spoken replies on.
- **Trust:** a trusted folder's settings, hooks and MCP servers can run, including ones added later. Before nouez records trust, it gives Claude a report of what would run. Your Claude Code permissions decide whether you are asked. The exception: inside a projects folder (picked by you, added from the phone, or the install default), a project whose settings run and allow nothing is trusted without asking, and the report comes after. Files a project's instructions import from outside its folder are listed for your yes too, once per project. To stop nouez recording either, turn on its `no_trust_write` setting.

### What it keeps

In `%LOCALAPPDATA%\nouez`. Setup backs up the `settings.json` files it edits beside the originals. Copies of `~/.claude.json` are kept in `%LOCALAPPDATA%\nouez\claude-json-backups`.

| What | Kept |
|---|---|
| Saved review patches (can contain secrets), reply copies and review rounds (can include the first message) | 14 days after the last change |
| Antigravity and OpenCode messages and replies, with any changes sent in them | Until the consultant is stopped, then 90 days |
| Antigravity and OpenCode consultant records including name, folder, standing instructions and Antigravity writer role | Until you delete them |
| The first message for a session Claude opens | Until the new window reads it; if it never does, until you delete it |
| Which conversation each resumed session continues | While it is open, then the newest 500 |
| Phone dispatcher logs (can contain session links) | About 1 MB each, plus one older copy |
| nouez's settings, and its latest saved usage (with paths of Claude Code's conversation files), scores and sign-in dates | Replaced when they change |
| Copies of `~/.claude.json` (can contain secrets) | Newest 20 |
| Which Claude Code sessions have spoken replies on (process numbers, never text) | Until the first change after no running session has them on |
| The spoken replies voice (Pocket TTS, its model and voice, about 90 MB) | Kept until you delete it |
| Usage log: projects, consultants, models and reasons for consulting (the `no_usage_log` setting turns it off) | A new one starts at 20 MB or 30 days; old ones stay a year, up to 100 MB |

Clean-up happens when nouez runs. Uninstalling leaves this folder, the dispatcher's folder and the settings backups; delete them yourself if you want them gone. Codex, Antigravity, OpenCode and Claude Code also keep their own history, which nouez doesn't clean up.

## Troubleshooting

Run `/nouez:setup`, or `server.py doctor` from a clone. It lists problems it finds and how to fix them.

## Contributing

Bugs and ideas: see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)

Spoken replies use [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) by Kyutai (MIT), downloaded on first use, not shipped with nouez. Its model weights are licensed by Kyutai under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the `jane` voice comes from speaker p339 of the [VCTK corpus](https://datashare.ed.ac.uk/handle/10283/3443) (CC BY 4.0).
