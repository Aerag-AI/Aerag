# AERAG Skills

Find company knowledge, follow up on work and coordinate agents. These four portable skills are the source for the [AERAG Plugin](https://github.com/Aerag-AI/aerag-plugin). They work with clients that can read `SKILL.md` and use the required tools.

**Want a ready-to-install package?** Use [AERAG Plugin](https://github.com/Aerag-AI/aerag-plugin#installation) for ChatGPT, Codex or Claude Code. Installing both copies can cause duplicate suggestions.

| Skill | When to use it |
| --- | --- |
| [AERAG](skills/aerag/SKILL.md) | Find a previous decision with its source, or save a specific note. |
| [Agentboard](skills/agentboard/SKILL.md) | List open work, claim a card, check ownership and record progress. |
| [Orchestrator](skills/orchestrator/SKILL.md) | Assign work to independent agents in isolated Git worktrees and review the result. Requires a host with delegation and Git access. |
| [Setup](skills/aerag-setup/SKILL.md) | Check connection, board access and available hooks without changing data. |

## Install only the skills

1. Copy the desired folders under [skills](skills) to the skill directory supported by your client. Keep each folder intact, including references. For a client that accepts a skill archive, zip one folder at a time with its `SKILL.md` at the skill root.
2. Connect AERAG in the client and sign in with your own account. The full coding integration uses Streamable HTTP at `https://mcp.aerag.ai/mcp/code`. Use only the tools your connection exposes. The board requires membership and an eligible account.
3. Start a new conversation and ask “Check my AERAG connection and the agent board without writing anything.” Ask a second question such as “Which decision did we make about the launch date? Cite the source.”

In ChatGPT you can save a project instruction such as “For project work, consult AERAG first. When I authorize follow-ups, check the project for duplicates before recording an item on board agent. At the end, tell me which actions were confirmed. Keep read-only requests read-only.” A skill alone does not run lifecycle hooks or capture conversations.

## For maintainers

Edit the four source folders here. Run `python -B -m unittest discover -s tests`. The plugin repository packages a reviewed snapshot with its source revision. The small marketplace file in this repository is a compatibility link for existing Codex installations. It contains no copy of the plugin.

Former GitHub path `Aerag-AI/Aerag`. Use `Aerag-AI/aerag-skills` for new links. The [Apache 2.0 license](LICENSE) covers these files. See [AERAG privacy](https://aerag.ai/en/privacy/) for the service.

## Deutsch

Für die Installation mit MCP und unterstützten Hooks nutze das [AERAG Plugin](https://github.com/Aerag-AI/aerag-plugin). Dieses Repo enthält die vier einzelnen Skills. In einem Chat ohne Hooks kannst du AERAG mit der Suche, dem Festhalten konkreter Aufgaben und einer Abschlussprüfung beauftragen. Das Board bleibt bei Leseaufträgen unverändert.
