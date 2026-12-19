# Install Fast Forward

Choose one route per assistant. The full downloads contain the same ten guides. For the v8 preview, use the files from this checkout. An install by repository name can give you the stable version.

**No installation** — Open the [single file](../dist/fast-forward.md), copy its raw text into a new chat or attach the file where supported, then ask “Use Fast Forward” followed by your task. If a chat has a small context limit, use the short [README preview](../README.md). The preview demonstrates the approach and omits the detailed guides.

**Keep it installed** — Choose the option for your assistant below. Your host controls skill discovery, uploads and tool access.

## Coding assistants

From a checkout of this preview, run the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add . --skill fast-forward
```

Select the assistants you use. A local project install targets the current directory. Add `-g` for a personal installation across projects. To inspect the available skill before installing, run `npx skills add . --list`.

For a manual install, put the extracted `fast-forward` directory in one of these locations. A correct installation ends in `skills/fast-forward/SKILL.md`. Keep the `references/` and `agents/` directories beside that file.

| Assistant | Personal location | How to start |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | Type `$fast-forward` followed by your task. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | Use the [Claude Code ZIP](../dist/fast-forward-claude-code.zip) and type `/fast-forward`. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` | Check `gemini skills list` and ask for Fast Forward by name. Project skills require a trusted workspace. |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.agents/skills/` | Check `opencode debug skill` and invoke Fast Forward explicitly. |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `~/.agents/skills/` | Request Fast Forward in a client with agent skills enabled. |
| [Cursor](https://cursor.com/docs/skills) | `~/.cursor/skills/` | Use the CLI’s Cursor target and check the installed skill in your client. |

The [standard ZIP](../dist/fast-forward.zip) includes the Codex invocation policy. The repository's [skill folder](../skills/fast-forward/) and the Claude Code ZIP also include `disable-model-invocation: true`. This host-specific field is removed from the standard ZIP for strict upload validators. The instructions are identical.

### Claude Code preview

Use the [Claude Code ZIP](../dist/fast-forward-claude-code.zip) or install from the local checkout. Use a separate test project if you already have a personal version and check which copy the assistant actually loaded. The marketplace installation follows the default branch.

## Chat assistants

- **ChatGPT** — If your workspace offers Skills, open Skills, choose Add, then Upload from your computer. Use the [standard ZIP](../dist/fast-forward.zip). Availability depends on your product and workspace settings. [OpenAI Help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **Claude** — Where custom skill uploads and code execution are enabled, upload the [standard ZIP](../dist/fast-forward.zip) with the enclosing folder intact. [Claude Help](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- **Gemini** — Paste the [single-file instructions](../dist/fast-forward.md) with your task or use them in a dedicated [Gem](https://support.google.com/gemini/answer/15235603?hl=en).
- **Other text assistants** — Paste the contents of that single file with a request such as “Apply Fast Forward to the following task.” It includes every guide, needs no file reader and works within the assistant's context limit. Where file uploads work, you can attach the file and ask the assistant to follow it for this task.

Automatic selection, note access and tool permissions vary by app. A pasted prompt cannot grant access to Obsidian. If you want to control exactly when the instructions are present, paste them only for the task at hand.

## Check your setup

Start a new session if the skill hasn't appeared. Try asking Fast Forward to fix a typo and return only the corrected sentence. If it adds commentary, check whether you have multiple installations or conflicting instructions.

When upgrading, move any older copy outside the skills directory before installing the replacement. Keep your own changes if you've edited that copy. To remove a folder installation, move the `fast-forward` folder out of the discovery path. For managed installations, use the host's uninstall control.
