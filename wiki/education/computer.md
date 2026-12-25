---
type: stage
name: Computer and Python
summary: The first stage of robotics - the terminal, Python, Git and a little C++, learned in the browser and on Linux, until you can run and change the program of a robot.
tags: [beginner-friendly, python]
keywords: [learn, course, beginner, programming, linux, ubuntu, terminal, command-line, git, github, c++, start, first-steps]
picks: [futurecoder, ubuntu-command-line, learn-git-branching]
build: Run a program that sizes a robot's motors, change it, and keep the change in Git
build_with: [concepts/size-a-drive-motor, guides/choose-a-robot-computer]
evidence: researched
last_verified: 2026-12-25
---

# Computer and Python

A robot is a computer with motors. Here you learn to use that computer. You need no knowledge before this stage, and no money.

## What to know

- **Terminal:** the window in which you type commands. The computer of a robot often has no screen, so you reach it this way.
- **Files and paths:** where you are, and where the program looks. "No such file" is nearly always a wrong folder.
- **Python:** variables, `if`, loops, functions, lists. With these five you can read most programs of a small robot.
- **Reading an error:** begin at the last line; it says what went wrong. The lines above say where.
- **Packages:** somebody else's code, installed with one command, in an environment of its own for each project.
- **Git:** a safe point after each step that works. When a change breaks the robot, you go back.
- **Linux:** most robot software is made for Ubuntu. You can try it beside Windows with
  [WSL](https://learn.microsoft.com/en-us/windows/wsl/install), so keep your computer as it is [1].
- **C++:** the language of firmware and of fast programs. Learn to read it later, when you need it.

<!-- index:start -->
## Learn it from

- **Start with [futurecoder](https://futurecoder.io/)** by Alex Hall and contributors. Python from the very first line, in small steps that the page checks while you type. Take it when you have never programmed and want to begin this minute, in the browser. *Interactive; beginner; free; no robot; from 2026.* Works without an account. Open source, also in Spanish, French, Polish, Tamil and Chinese.
- **Then, or instead: [The Linux command line for beginners](https://ubuntu.com/desktop/docs/en/latest/tutorial/the-linux-command-line-for-beginners/)** by Canonical, the maker of Ubuntu. Open a terminal, move between folders, make, move and search files, and what sudo does. Take it when a robot's guide tells you to type commands and you do not know what they do. *Tutorial; beginner; free; no robot; from 2026.* Needs Ubuntu or another Linux. An older copy on the same site says itself that this one replaces it.
- **Then, or instead: [Learn Git Branching](https://learngitbranching.js.org/)** by Peter Cottle. Commit, branch, merge and go back in Git, as a tree that changes with each command. Take it when you can use a terminal, and Git still feels like magic. *Interactive; beginner; free; no robot.*

[6 more for this stage](courses/README.md#computer-and-python) in the list of courses.
<!-- index:end -->

## Build this

**A robot's sum, without a robot.** This wiki has a program that says how strong the motors of a robot must be. With Git and Python installed:

```bash
git clone https://github.com/jewel-nath/robotics-wiki.git
cd robotics-wiki
python tools/calc/drive_motor.py --mass 3 --wheel-diameter 65 --speed 0.4
```

Change the mass and see what follows. Then write a program of your own of about 20 lines: it asks for mass and wheel, and prints the torque for ramps
of 0, 5 and 10 degrees. The formula is on [the page of that program](../concepts/size-a-drive-motor.md). Make a branch, and commit after each step
that works.

**Then the real one:** the small computer that a robot carries. [Which one](../guides/choose-a-robot-computer.md) depends on the robot, so wait with
buying it until the stage [Robot Software](robot-software.md).

## Ready when

These marks are our own judgement, not a standard:

- Your program and the wiki's program give the same torque for three robots.
- You break your program on purpose, and find the line from the error alone.
- You go back to the version of yesterday with Git and lose nothing.

## Sources

1. [Microsoft: install Linux on Windows with WSL](https://learn.microsoft.com/en-us/windows/wsl/install), accessed 2026-12-25
