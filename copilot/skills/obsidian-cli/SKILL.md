---
name: obsidian-cli
description: Use the official Obsidian CLI for tasks needing Obsidian's running app: open notes/tabs, workspace state, daily notes, typed properties, tasks, links/backlinks, Bases queries, templates, link-aware moves, plugin commands and plugin/theme debugging. Not for ordinary filesystem operations.
license: MIT
metadata:
  copilot-enabled-agents: claude, codex, opencode
  copilot-builtin-version: "2"
  copilot-upstream-revision: "a1dc48e68138490d522c04cbf5822214c6eb1202"
---

# Obsidian CLI

Use the CLI only for behavior that depends on Obsidian's running application,
indexes, settings, command registry, or developer runtime. Use normal shell
filesystem tools for ordinary file reads, writes, directory listing, and text
search.

## Capability probe and fallback

Copilot exposes the terminal-capable executable from the running Obsidian
installation as <code>COPILOT_OBSIDIAN_CLI</code> when it can resolve one.
Prefer that exact path over <code>obsidian</code> from `PATH`, and always invoke
it as a quoted executable. Probe it using the active shell:

~~~bash
obsidian_cli="${COPILOT_OBSIDIAN_CLI:-obsidian}"
"$obsidian_cli" version
~~~

~~~powershell
$obsidianCli = if ($env:COPILOT_OBSIDIAN_CLI) { $env:COPILOT_OBSIDIAN_CLI } else { "obsidian" }
& $obsidianCli version
~~~

A command being present on PATH is not sufficient: the probe must exit
successfully. If the probe fails, continue with ordinary filesystem tools where
they can satisfy the request; briefly tell the user only when the missing
runtime capability matters. Do not install Obsidian, change PATH, register the
CLI, or raise the plugin's minimum version. Commands differ by version — inspect
live help (`obsidian help <command>`) before using unestablished syntax. If the
probe fails and the runtime is truly needed, tell the user to open Obsidian and
enable **Settings → General → Command line interface**.

## Target precisely

Put <code>vault=&lt;name-or-id&gt;</code> before the command whenever the vault
is known. Use <code>path=</code> for an exact vault-relative path; use
<code>file=</code> only when Obsidian's wikilink-style resolution is desired.
Do not rely on the active vault or file when a precise target is available.
Parameters use <code>name=value</code>; quote values with spaces.

## Command families（按需读参考）

日常高频：daily notes、properties/tags、tasks、backlinks/links/unresolved/orphans、
bases/base:query、templates、tabs ids / workspace ids、link-aware move/rename。
完整命令家族、打开笔记的分类规则与 `eval` 示例见
[references/commands.md](references/commands.md)；插件/主题开发与 `dev:*` 调试也在该文件。
本库的安全用法、`vault=`/`path=` 约定与相关笔记见
[references/vault-usage.md](references/vault-usage.md)。

## Preserve the host session

Never reload or restart the Obsidian app or window from an agent session. Never
reload, disable, or uninstall the Copilot plugin hosting the agent. In
particular, do not use: any CLI command that reloads/restarts the app, window or
renderer; any plugin reload/disable/uninstall targeting Copilot; restricted-mode
changes; or a command ID / JS expression / CDP call that performs an equivalent
teardown. This is a hard prohibition. Tell the user to perform the reload
manually after the session ends.

## Risky operations require explicit intent

Do not permanently delete, restore local-history/Sync, publish/unpublish,
install/uninstall plugins or themes, or run mutating `eval`/CDP calls merely
because they are available. Confirm the request authorizes the exact target and
effect; prefer reversible variants (e.g. trash-backed deletion).

## Exclusions

Do not teach or use the TUI, clipboard output, undocumented flags, platform
registration repairs, or CLI equivalents of generic filesystem operations.

## Attribution

Adapted from <code>kepano/obsidian-skills</code> at revision
<code>a1dc48e68138490d522c04cbf5822214c6eb1202</code>. See <code>LICENSE</code>.
