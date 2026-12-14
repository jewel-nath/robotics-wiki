---
description: Start a new robot project as its own git repo from the project template, in projects/<name> or in a parent folder you name.
argument-hint: <name> [parent folder] [what the robot is for]
---

Start a project from **$ARGUMENTS**, as [projects/README.md](../../projects/README.md) describes.

1. **Name.** Turn the first word of the arguments into a kebab-case slug.
2. **Where.** If the second word is a path (it starts with `.`, `/` or a drive letter, or holds `/`
   or `\`), the project goes in `<that path>/<name>/`, beside the wiki. Otherwise it goes in
   `projects/<name>/`, and the rest of the arguments describe the robot. Stop and tell the user if
   the folder already exists.
3. **Copy** everything in `templates/project/`, including `.gitignore` and `docs/`, to the folder.
4. **Fill in** `PROJECT.md` from the description and this conversation: name, summary, category,
   stage `idea`, visibility `private`. Leave anything unknown empty. Leave `wiki:` empty when the
   lookup in the template's `CLAUDE.md` finds this wiki from the new folder; otherwise set it to the
   relative path. Replace `<Project name>` in `CLAUDE.md` and `README.md`.
5. **Check** the wiki does not track it. For `projects/<name>/`,
   `git check-ignore projects/<name>/PROJECT.md` must print the path; a folder outside the wiki is
   never tracked by it.
6. **Ask** before running `git init` in the project folder, before its first commit, and before
   adding a remote. Commit project files only with `git -C <project folder>`.
7. **Report** the path and which folder to open in the agent (the wiki for `projects/`, the parent
   folder or the project otherwise), and suggest next steps: the page for the robot's application
   area in `wiki/applications/` (existing products, gaps, project ideas), requirements in
   `PROJECT.md`, and reference robots from the Robot Atlas with `/compare`.
