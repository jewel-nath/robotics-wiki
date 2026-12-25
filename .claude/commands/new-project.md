---
description: Start a new robot project as its own git repo from the project template, in projects/<name> or in a parent folder you name.
argument-hint: <name> [parent folder] [what the robot is for]
---

Start a project from **$ARGUMENTS**, as [projects/README.md](../../projects/README.md) describes.

1. **Name.** Turn the first word of the arguments into a kebab-case slug.
2. **Where.** The second word is a parent folder only if it names a folder that already exists,
   relative to the wiki's root (`..` is the folder around the wiki); otherwise it starts the
   description of the robot. With a parent folder outside the wiki, the project goes in
   `<parent>/<name>/`. With none, or with a parent inside the wiki, it goes in `projects/<name>/`;
   say so when you moved it there. Stop and tell the user if the project folder already exists.
3. **Copy** everything in `templates/project/`, including `.gitignore` and `docs/`, to the folder.
4. **Fill in** `PROJECT.md` from the description and this conversation: name, summary, types,
   stage `idea`, visibility `private`. Leave anything unknown empty. Leave `wiki:` empty when the
   lookup in the template's `CLAUDE.md` finds this wiki from the new folder; otherwise set it to the
   relative path. Replace `<Project name>` in `CLAUDE.md` and `README.md`.
5. **Check** the wiki does not track it. For `projects/<name>/`,
   `git check-ignore projects/<name>/PROJECT.md` must print the path; if it prints nothing, stop
   and tell the user. A folder outside the wiki is never tracked by it.
6. **Ask** before running `git init` in the project folder, before its first commit, and before
   adding a remote. Commit project files only with `git -C <project folder>`.
7. **Report** the path and which folder to open in the agent (the wiki for `projects/`, the parent
   folder or the project otherwise). Then offer to begin with the first playbook,
   [playbooks/requirements.md](../../playbooks/requirements.md), one step at a time: the application area in
   `wiki/applications/`, robots to compare with `/compare`, and the table of requirements in `PROJECT.md`.
   A kit, a copied robot or a simulation needs fewer stages: [which ones](../../playbooks/README.md#which-stages-you-need).
   Cross out the others in the table of gates.
