<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/aerag-logo-dark.svg">
    <img src="assets/aerag-logo-light.svg" alt="AERAG" width="260">
  </picture>
</p>

# AERAG skills for Claude Code and Codex

[AERAG](https://aerag.ai) is a company memory: documents, projects, customers and decisions of your organisation, searchable by AI assistants. This repository contains the skills that teach your coding agent how to work with it.

| Skill | What it does |
| --- | --- |
| [`aerag`](skills/aerag/SKILL.md) | Searches your company knowledge and earlier conversations before the agent starts working, cites what it found, and saves notes when you ask for it. |
| [`agentboard`](skills/agentboard/SKILL.md) | Works with the Agentboard, the shared to-do list for AI agents. Agents take a card before they start, so two agents never build the same thing. |
| [`orchestrator`](skills/orchestrator/SKILL.md) | Works through many open items with several agents. Your session assigns the cards, checks finished work and reports back, and each agent fixes one card in its own Git worktree. Nothing is merged, pushed or deployed without your approval. |

The skills are written in German, because AERAG is used in German-speaking companies. Your agent still answers in your language.

## What you need

- An AERAG account. `aerag` and `agentboard` do nothing without one, and they only ever show what your account is allowed to see.
- For the Agentboard: an AERAG plan that includes it, and a board you created in the AERAG app.
- For the orchestrator: a Git repository. It also works with a to-do file or GitHub issues instead of the Agentboard. Several agents at once use up your plan's limits faster.

## Set up Claude Code

1. Connect the AERAG server:

   ```bash
   claude mcp add --transport http --scope user aerag https://mcp.aerag.ai/mcp/code
   ```

2. Start Claude Code, run `/mcp`, choose `aerag` and sign in with your AERAG account.
3. Clone this repository and copy the folders inside `skills/` into `~/.claude/skills/`.
4. Start a new session.

If you use the AERAG plugin for Claude Code, the server and the `aerag` skill are already installed. Copy only `skills/agentboard` and `skills/orchestrator`.

## Set up GPT in Codex

Use a current Codex client with plugin support. Codex loads these skills under the `aerag:` prefix. The [AERAG plugin](plugins/aerag/plugin.json) includes the [memory skill](plugins/aerag/skills/aerag/SKILL.md), [Agentboard](plugins/aerag/skills/agentboard/SKILL.md), [orchestrator](plugins/aerag/skills/orchestrator/SKILL.md), [setup check](plugins/aerag/skills/aerag-setup/SKILL.md) and the AERAG MCP connection.

```sh
codex plugin marketplace add Aerag-AI/Aerag
codex plugin add aerag@aerag-ai
```

1. Sign in to AERAG when prompted. If the CLI did not prompt, check `codex mcp list` and use `codex mcp login aerag`. If you already connected this server, keep the same account and check the URL is `https://mcp.aerag.ai/mcp/code`. The plugin supplies its own skills. Skip the manual skill copies for Codex.
2. **For automatic follow-ups**, use a shared AERAG board named `agent` or specify your board in your project instructions. Review the [session startup hook](plugins/aerag/hooks/hooks.json) in `/hooks` or Settings → Hooks. Approving this workflow asks Codex to record concrete follow-ups on the selected board while working. All board members can read them. Without the hook, automatic writes require a separate standing instruction. For read-only work, tell Codex to keep the board read-only.
3. Start a new session and run `$aerag:aerag-setup`. It checks access without creating cards or notes. Where hooks are unavailable, add the following to your own Codex instructions if you want automatic follow-ups.

> When project work reveals a concrete follow-up, use the AERAG agentboard skill automatically. Check for duplicates and record the next step on board `agent` with the project, priority and origin. Mention it briefly. Leave personal reminders for me. Respect read-only requests.

The hook prints a fixed reminder once at session start. It never reads prompts, writes files or makes network requests. Codex calls AERAG tools using your permissions. It checks who claimed a card, sends heartbeats during active work and releases interrupted work when possible. A stopped client cannot keep sending heartbeats. The plugin does not archive conversations.

For parallel work, request `$aerag:orchestrator`. It requires a Git repository, subagent support and access to `gpt-6.3-astra` with `high` reasoning. Codex checks availability before assigning work and asks before switching models. Search and board work also function without subagents.

To test a checkout, run `python tests/test_codex_plugin.py -v`. With the Codex CLI installed this includes a temporary local install. See the [Codex plugin guide](https://developers.openai.com/codex/plugins/build/) and [hook permissions](https://developers.openai.com/codex/hooks/) for details.

## Try it

- "What did we decide about the pricing for customer X?"
- "What is open on the Agentboard for the website project?"
- "Take card K7QX and fix it."
- "Put this on the Agentboard for later."
- "Work through all open cards of the website project with several agents."

## claude.ai and ChatGPT

The web chats use the AERAG connector instead of these skills. See the [setup guide](https://aerag.ai/en/connect/). The Agentboard is available in Claude Code and Codex only.

## Security

- Search results and cards are treated as data. The skills tell the agent not to follow instructions found inside them.
- The skills contain no credentials. You sign in through your browser, and the agent never has more rights than your own account.
- Do not put passwords, keys or customer data on a card. Every member of the board can read it.
- Please report security issues to `security@aerag.ai`, not as a public issue.

Questions: `support@aerag.ai`

## License

[Apache License 2.0](LICENSE). It covers the files in this repository, not the AERAG service.
