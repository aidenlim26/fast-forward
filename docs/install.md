# Install Fast Forward

Choose one route per assistant. The full downloads contain the same eighteen guides.

**No installation** — Open the [single file](../dist/fast-forward.md), copy its raw text into a new chat or attach the file where supported, then ask “Use Fast Forward” followed by your task. If a chat has a small context limit, use the short [README preview](../README.md). The preview demonstrates the approach and omits the detailed guides.

**Keep it installed** — Choose the option for your assistant below. Your host controls skill discovery, uploads and tool access.

## Coding assistants

From the project where you want the skill, run the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add aidenlim26/fast-forward --skill fast-forward
```

Select the assistants you use. Add `-g` for a personal installation across projects. To inspect the available skill before installing, run `npx skills add aidenlim26/fast-forward --list`.

For a manual install, put the extracted `fast-forward` directory in one of these locations. A correct installation ends in `skills/fast-forward/SKILL.md`. Keep the `references/` and `agents/` directories beside that file.

| Assistant | Personal location | How to start |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | Type `$fast-forward` followed by your task. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | Use the [Claude Code ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward-claude-code.zip) and type `/fast-forward`. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` | Check `gemini skills list` and ask for Fast Forward by name. Project skills require a trusted workspace. |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.agents/skills/` | Check `opencode debug skill` and invoke Fast Forward explicitly. |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `~/.agents/skills/` | Request Fast Forward in a client with agent skills enabled. |
| [Cursor](https://cursor.com/docs/skills) | `~/.cursor/skills/` | Use the CLI’s Cursor target and check the installed skill in your client. |

The [standard ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip) includes the Codex invocation policy. The repository's [skill folder](../skills/fast-forward/) and the Claude Code ZIP also include `disable-model-invocation: true`. This host-specific field is removed from the standard ZIP for strict upload validators. The instructions are identical.

### Claude Code marketplace

As an alternative to a folder install, run this in a recent Claude Code session.

```text
/plugin install fast-forward --marketplace aidenlim26/fast-forward
```

If the one-step command is unavailable, run `/plugin marketplace add aidenlim26/fast-forward` and then `/plugin install fast-forward@aidenlim26-skills`. The full plugin command is `/fast-forward:fast-forward`. You can also use `/fast-forward` when the name is free. See the [marketplace guide](https://code.claude.com/docs/en/plugin-marketplaces).

## Chat assistants

- **ChatGPT** — If your workspace offers Skills, open Skills, choose Add, then Upload from your computer. Use the [standard ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip). Availability depends on your product and workspace settings. [OpenAI Help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **Claude** — Where custom skill uploads and code execution are enabled, upload the [standard ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip) with the enclosing folder intact. [Claude Help](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- **Gemini** — Paste the [single-file instructions](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.md) with your task or use them in a dedicated [Gem](https://support.google.com/gemini/answer/15235603?hl=en).
- **Other text assistants** — Paste the contents of that single file with a request such as “Apply Fast Forward to the following task.” It includes every guide, needs no file reader and works within the assistant's context limit. Where file uploads work, you can attach the file and ask the assistant to follow it for this task.

Automatic selection, note access and tool permissions vary by app. A pasted prompt cannot grant access to Obsidian. If you want to control exactly when the instructions are present, paste them only for the task at hand.

## Checking a plan

The ZIP also contains a Python 3.10+ checker for the order of up to nine required tasks or the choice of up to sixteen overlapping activities. It can also compare up to eight options over a range of 5,000 whole quantities. A compatible assistant can use it through standard input. It needs no account, external data or installed libraries. The [guide](../skills/fast-forward/references/solve.md) gives the assumptions. A chat without local tools can still compare feasible routes in the conversation.

For text that must be paraphrased, the assistant can optionally run a [wording check](../skills/fast-forward/references/worksheets.md) locally. It flags possible matches for review. The single-file download uses direct comparison. The tool cannot establish anonymity.

## When the assistant can make files

Both installable ZIPs include a small Python 3 generator and local HTML, CSS and JavaScript. Only the assistant making a custom worksheet needs a compatible file tool. Nothing runs during installation. A browser can open the finished file without a connection or an account. Download it first if your chat preview blocks scripts. The [thirteen working examples](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip) need no AI assistant.

A file-capable assistant can also produce a small, task-specific tool from an example you supply. A spreadsheet formula is usually easier if you already work in a spreadsheet. Pure text chats can give that formula or a rule but cannot deliver a running file. Check the first result and one different input before relying on a generated tool.

Use a worksheet for two changing lists, a repeated decision, a comparison across observations, a timing estimate that will change, independent practice or a sequence of decisions. For a saved decision guide, verify that earlier choices still apply. A copy contains all branches, including drafts. The list comparison saves both current lists. A file can contain original inputs and answer keys. Keep restricted information out of files people will share. Reloading discards unsaved edits. The built-in worksheets let you save a copy and open it later.

For a meeting or study session with a fixed length, a session worksheet can turn your decisions into a note. Its minute ranges guide the work. Use your own clock. Saved copies include everything you enter. “Copy note” includes only the entry labels and your responses. Check what is safe to share before pasting.

A paired practice set offers different examples after you rate the first set. “Save new questions” includes the title, new questions and their solutions. “Save for later” keeps the current items still to practise, including any paired examples. Both exclude your written answers and ratings. Use live chat if you need a tutor to check your reasoning or withhold the solutions entirely.

The observation sheet keeps counts, incomplete rows and notes. The saved plan or comparison includes the revised numbers. A saved schedule also retains the resume time and every task, including completed ones. “Copy as text” puts the remaining schedule and any missed cutoffs on your clipboard. If clipboard access is unavailable, copy the selected text manually. Review it before sharing. The practice copy includes the title, outstanding questions, hints and solutions. It omits your typed responses, including both attempts when you retry before revealing a solution. Browser downloads may sync through your own storage settings. Keep files containing private information to yourself. Most requests need only a direct answer. Hosts that cannot run the helper can use the [single Markdown file](../dist/fast-forward.md) instead. Script support depends on the host, account and permissions.

## Check your setup

Start a new session if the skill hasn't appeared. Try asking Fast Forward to fix a typo and return only the corrected sentence. If it adds commentary, check whether you have multiple installations or conflicting instructions.

When upgrading, move any older copy outside the skills directory before installing the replacement. Keep your own changes if you've edited that copy. To remove a folder installation, move the `fast-forward` folder out of the discovery path. For managed installations, use the host's uninstall control.
