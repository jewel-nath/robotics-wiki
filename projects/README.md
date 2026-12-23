# Projects

Your own robots. **Each project is its own git repo**, so your work stays yours while the wiki stays
the shared brain. A project can sit in one of three places; pick the one that fits how you work:

| Setup | Folders | Open in your agent | The wiki, seen from the project |
|---|---|---|---|
| **Project inside the wiki** | `robotics-wiki/projects/<name>/` | the wiki | `../..` |
| **Wiki inside the project** | `<name>/robotics-wiki/` | the project | `./robotics-wiki` |
| **Side by side**, in a workspace folder of your own | `<workspace>/robotics-wiki/` and `<workspace>/<name>/` | the workspace folder, or the project | `../robotics-wiki` |

A fourth way needs no folder at all: [install the wiki as a plugin](../README.md#use-it) in the project. That copy is for reading; to
give something back, clone the wiki.

Neither repo ever commits the other: the wiki ignores everything in this folder except this file,
and the project template ignores a `robotics-wiki/` folder.

```
<project>/
├── PROJECT.md       ← the card: goal, stage, stack, wiki pages and skills used, open questions
├── CLAUDE.md        ← project rules, and how to find the wiki
├── .claude/skills/  ← skills only this project needs
└── docs/ cad/ pcb/ firmware/ ros2_ws/ sim/ videos/
```

## How a project finds the wiki

The project's agent takes the first of these folders that holds `wiki/`, `skills/` and an
`AGENTS.md` whose first line is `# Robotics Wiki — agent guide`:

1. the `wiki:` path in the project's `PROJECT.md`, when it is set;
2. `./robotics-wiki`;
3. `../robotics-wiki`;
4. `../..`.

Set `wiki:` only when the wiki sits somewhere else or under another folder name. The rule is in the
project template's `CLAUDE.md`, so every new project has it.

## All the skills in one workspace

Opened in a workspace folder, Claude Code finds neither the wiki's skills nor those in a project's own `.claude/skills/`. Two small
files in the workspace folder load them all. Each skill is read from its own folder: there is no copy to keep in step, and a changed
skill is there in the next session.

`.claude-plugin/marketplace.json` names the folders:

```json
{
  "name": "workspace-skills",
  "description": "The skills of every project here",
  "owner": { "name": "<you>" },
  "plugins": [
    { "name": "robotics-wiki", "source": "./robotics-wiki" },
    { "name": "rover", "source": "./rover/.claude" }
  ]
}
```

`.claude/settings.json` switches them on. If the file is there already, add these two entries to it:

```json
{
  "extraKnownMarketplaces": {
    "workspace-skills": { "source": { "source": "directory", "path": "./" } }
  },
  "enabledPlugins": {
    "robotics-wiki@workspace-skills": true,
    "rover@workspace-skills": true
  }
}
```

- **The first session on a computer only takes note of the list.** From the second on the skills are there, as `robotics-wiki:sim-mujoco`
  or `rover:<skill>` (run on Windows with Claude Code 2.1.355, 2026-12-24).
- **A skill does not show, or shows without a description?** Its header is broken: `claude plugin validate rover/.claude/skills` says where.
  A description over several lines needs `>-` after `description:`, and indented lines.
- **One home for each skill.** What any robot builder could use belongs in the wiki, what holds for one robot alone in that project. The same
  skill in both has to be corrected twice.

## Start a project

- **Inside the wiki:** in Claude Code at the wiki's root, run `/new-project <name> [what it is for]`.
- **Side by side:** run `/new-project <name> <parent folder> [what it is for]`, for example
  `/new-project rover .. a small outdoor rover`.
- **By hand, or in another agent:** copy [templates/project/](../templates/project/) to the
  project's folder, fill in `PROJECT.md`, then run `git init` there and add its remote.
- **An existing project:** clone the wiki into it or beside it
  (`git clone https://github.com/jewel-nath/robotics-wiki.git`), then add the template's
  `PROJECT.md` and the "The wiki" and "Rules" sections of its `CLAUDE.md`. When the wiki is inside,
  add `robotics-wiki/` to the project's `.gitignore`.

## Bring in an existing repo

Push everything in the old folder, then clone it fresh into its new place and check it works before
archiving the old folder. Moving the folder instead breaks paths that tools store in absolute form:
git worktrees, and the package links that npm makes for workspaces.

## Where a change is committed

| Change | Repo |
|---|---|
| The project's CAD, BOM, plans, firmware, decisions, video sources | the project's repo |
| A general lesson: a tool trap, a part finding, a cost, robot research, a new MCP server | the wiki, through `/promote` |
| Machine-specific config | nowhere (gitignored) |

Before committing, check which repo each changed file belongs to, and commit with
`git -C <that folder>`. How a lesson travels from a project into the wiki, and on to a pull
request, is in [CONTRIBUTING.md](../CONTRIBUTING.md).
