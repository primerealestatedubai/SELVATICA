# Working rules for Claude sessions on Selvática

## Publishing lock between sessions (standing instruction from the user)

Several Claude sessions work on this project at the same time. **Session 1** is the
"Real estate walkthrough website" cloud session (`session_015pAy59hLmWkQYagZRnbJ5r`,
branch `claude/magical-newton-votirn`). Two sessions must never publish at the same time.

Whenever the user says **push to GitHub** or **publish to the Claude artifact**
(https://claude.ai/artifact/HDT857Z57ybAPejsESmeyz), first make sure the other session is
not publishing:

1. Check the other session: `get_session` (is a turn running?) and `list_events`
   (any push, publish_version or edit_version in its latest events?).
2. Send it a message (`send_message`): what you are about to publish (GitHub or artifact),
   and ask it to hold any publishing until you confirm you are done.
3. Wait until it replies, or until its latest events show no publish in progress, before
   you publish. If it is mid-publish, wait for it to finish and then pull its work first.
4. Before a GitHub push: `git fetch` and merge the remote branch (never force-push or
   rebase). Before an artifact publish: re-read the live version and use it as base_version.
5. When done, message the other session with the new commit hash or artifact version so
   it pulls or re-reads before its next edit.

Answer the same way when the other session asks to publish: report whether you are
publishing, and hold your own publishing until it says it is done.

## Other rules
- Push or publish only when the user says so. No pull requests unless asked.
- GitHub Pages deploys from `claude/magical-newton-votirn` (not `main`); the live site is
  https://primerealestatedubai.github.io/SELVATICA/site/index.html
- `site/index.html` is one large file: always pull before editing it.
