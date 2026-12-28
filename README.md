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

## Set up Codex

1. Connect the AERAG server and sign in:

   ```bash
   codex mcp add aerag --url https://mcp.aerag.ai/mcp/code
   codex mcp login aerag
   ```

2. Clone this repository and copy the folders inside `skills/` into `~/.agents/skills/`.
3. Start a new session.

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
