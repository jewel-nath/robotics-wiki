# Can an AI find the answer?

Questions that a builder would ask, for example "Which robots move on swerve modules?" or "May I sell a product with these
weights?". Each has an answer that was checked on the pages. An AI agent gets a copy of the wiki and the questions, and nothing else. Two
of them have no answer in the wiki, because saying so is part of the test.

## Run it

It uses your own Claude Code or Codex, signed in, and counts against your plan. A run of 40 questions takes a minute to a minute and a half.

```bash
uv run tools/ai-test/run.py claude --model claude-haiku-5-5
```

```bash
uv run tools/ai-test/run.py codex --model gpt-6-luna --effort medium
```

- **Right:** the answer holds every pattern that [questions.yaml](questions.yaml) asks for. Read the ones marked wrong yourself: a
  right answer in other words also happens. Then widen the pattern.
- **Right page:** the file it names is one where the answer stands.
- **Take a small model.** A large one finds everything, and shows no difference between a good wiki and a bad one.
- **Run it twice.** The same model on the same files moves by one to three answers.
- `--wiki FOLDER` asks another copy, such as an older one, to compare the two.

**When to run it:** after a change to `AGENTS.md`, to the lists or to many pages. The lint checks on every push that the answers
still stand on their pages, so the test cannot grow old unnoticed.

## Results with 40 questions

Two runs each, unless the row says otherwise, with four sessions side by side. **Right** counts after every answer marked wrong was read and the
patterns were widened; in brackets stands what the script said first.

| Date | Wiki | Agent | Right, of 40 | From the right page | Seconds |
|---|---|---|---|---|---|
| 2026-12-25 | `a6b3127`, everything planned so far is written | Claude Haiku 5.5 | 40, 40 (39, 40) | 40, 40 | 79, 86 |
| 2026-12-25 | the same | GPT-6 Luna, medium effort | 36, 36 (33, 33) | 38, 39 | 60, 61 |
| 2026-12-25 | the same, as the plugin installed in Codex, one run | GPT-6 Luna, medium effort | 37 (35) | 39 | 101 |
| 2026-12-25 | after the fixes that these runs asked for, all four runs at once | Claude Haiku 5.5 | 40, 40 (40, 39) | 40, 40 | 80, 61 |
| 2026-12-25 | the same | GPT-6 Luna, medium effort | 38, 36 (38, 35) | 39, 38 | 69, 56 |

**What this shows.** Claude's small model finds everything. The other misses two to four of 40, and mostly others each time: after the fixes it found
all that it had missed before, and missed five others. So the fixes helped those questions, and the total says little.

**The installed plugin works in Codex.** It was installed by the two lines of the [README](../../README.md#use-it) and asked from an empty folder, with this
folder taken out of the installed copy, because the answers stand here. All four sessions opened the skill
`wiki-lookup`, then `AGENTS.md`, then the lists and pages, and two of them ran calculators. At each start Codex also tried to fetch the newest version and gave up after 30 seconds; the installed copy answered all the same.

**What it changed on 2026-12-25:**

- That the course with Duckietown is still on ROS 1 stood only in our list of refused courses. No run of Luna found it. The stage on robot software says it now.
- Asked for all robots on swerve modules, Luna opened single robots and named three of six. `AGENTS.md` shows the search that gives all six in one line.
- The price of an ordinary WebSocket and what makes it cheap stood three sentences apart, and two runs gave only the price. They stand together now.
- The guide on walking did not say why an old Playground tutorial fails, the overview of the playbooks not what feeds the robot before the battery, and
  the one line on Data Scaling Laws not how many rooms: 32.
- What 40 ohm on a CAN bus means stood in the list of faults and in a skill, but not on the pages about CAN.
- One session started a calculator with `uv`, which its sandbox refused, and then guessed the wire. `AGENTS.md` says that plain Python is enough.
- After the fixes Luna did not say how a program gets the distance from a picture; the overview of the stages says it now, and asked again it got that twice out of
  twice. Nor did it name the SO-101 as the arm to build, though the overview does. Asked again, it got the arm three times out of five: twice it said that the
  wiki does not say it, and named no page.

Not mended, because the answer stands plainly on its page and the other runs found it: which wheel motors for 35 kg, which world model runs on
8 GB, and how a stop button holds its relay.

## Results with 20 questions

Two runs each, unless the row says otherwise, with four sessions side by side.

| Date | Wiki | Agent | Right, of 20 | From the right page | Seconds |
|---|---|---|---|---|---|
| 2026-12-23 | `29ad7aa`, before the pages and lists were made shorter | Claude Haiku 5.5 | 20, 19 | 19, 19 | 32, 30 |
| 2026-12-23 | the same | GPT-6 Luna, medium effort | 18, 18 | 17, 18 | 29, 28 |
| 2026-12-23 | after it | Claude Haiku 5.5 | 20, 20 | 20, 20 | 54, 33 |
| 2026-12-23 | the same | GPT-6 Luna, medium effort | 20, 18 | 19, 17 | 31, 33 |
| 2026-12-23 | each list page begins with its table | Claude Haiku 5.5 | 20, 20 | 20, 20 | 30, 26 |
| 2026-12-23 | the same | GPT-6 Luna, medium effort | 16, 18 | 18, 20 | 43, 26 |
| 2026-12-23 | robots sorted by cost | Claude Haiku 5.5 | 20, 20 | 20, 20 | 25, 26 |
| 2026-12-23 | the same | GPT-6 Luna, medium effort | 19, 18 | 20, 18 | 29, 26 |
| 2026-12-23 | parts and six guides added, four questions swapped | Claude Haiku 5.5 | 19, 18 | 19, 19 | 29, 29 |
| 2026-12-23 | the same | GPT-6 Luna, medium effort | 18, 18 | 19, 19 | 29, 26 |
| 2026-12-23 | after the fixes that these runs asked for | Claude Haiku 5.5 | 20, 20 | 19, 20 | 31, 35 |
| 2026-12-23 | the same | GPT-6 Luna, medium effort | 20, 19 | 20, 20 | 37, 31 |
| 2026-12-24 | guides on boards, servers, voice, imports and licences added, five questions swapped | Claude Haiku 5.5 | 19, 20 | 19, 20 | 26, 26 |
| 2026-12-24 | the same | GPT-6 Luna, medium effort | 17, 18 | 18, 19 | 33, 26 |
| 2026-12-24 | after the fixes that these runs asked for | Claude Haiku 5.5 | 20, 19 | 20, 19 | 20, 24 |
| 2026-12-24 | the same | GPT-6 Luna, medium effort | 20, 18 | 20, 18 | 34, 29 |
| 2026-12-24 | `aa428bc`, every page in its new folder | Claude Haiku 5.5 | 20, 20 | 20, 20 | 26, 33 |
| 2026-12-24 | the same | GPT-6 Luna, medium effort | 20, 19 | 20, 20 | 28, 33 |
| 2026-12-24 | the components' figures and prices in rows | Claude Haiku 5.5 | 19, 20 | 19, 20 | 28, 33 |
| 2026-12-24 | the same, four runs | GPT-6 Luna, medium effort | 17, 18, 17, 17 | 18, 18, 19, 19 | 35, 45, 26, 23 |
| 2026-12-24 | after the fix that these runs asked for | GPT-6 Luna, medium effort | 20, 19 | 20, 19 | 24, 30 |
| 2026-12-24 | `aa428bc` again, at the same time, to compare | GPT-6 Luna, medium effort | 19, 18 | 20, 18 | 35, 23 |
| 2026-12-24 | each folder of components has a list of its own | Claude Haiku 5.5 | 18, 20 | 18, 20 | 28, 25 |
| 2026-12-24 | the same | GPT-6 Luna, medium effort | 17, 19 | 18, 19 | 40, 40 |
| 2026-12-24 | those lists show the note of a model too | Claude Haiku 5.5 | 20, 19 | 20, 18 | 36, 42 |
| 2026-12-24 | the same | GPT-6 Luna, medium effort | 17, 20 | 18, 20 | 34, 38 |
| 2026-12-24 | each job of Build with AI has three short pages, one run each | Claude Haiku 5.5 | 20 | 19 | 30 |
| 2026-12-24 | the same | GPT-6 Luna, medium effort | 18 | 19 | 41 |

**What this shows.** Both companies' small models find nearly everything in this wiki, and did so before the changes too. Claude's gets 18 to 20
of 20. The other moves between 16 and 20 on the same day, so two runs are too few to call a small difference an
improvement. What the test is good for is finding faults:

**What the test changed on its first day:**

- The list of models showed the licence of the code alone. An AI could read that GR00T is free for a product, while the weights of its
  older versions are not. The list now shows both.
- The robot list did not say how many arms a robot has, and one model offered a one-armed robot as the cheapest with two. It has a column now,
  and each kind of robot starts with the cheapest.
- The page on MuJoCo said that a hollow part "closes up", but not that nothing falls into it, which is what people see and ask.
- The guide on the emergency stop and the safety skill did not know of each other.
- The circuit board page gave a measured noise without the simulated one beside it, and the drawing skill did not say that a DXF holds no
  thickness.

**What it changed on 2026-12-24:**

- LVGL had no page, so a question about it ended at the list of software. Writing the page showed that LVGL's README lists Hindi,
  while its own documentation and an open report say otherwise.
- The chip's page named the reason why a board with a joystick may not start, but not the way out.
- The Jetson's price had moved into its row, and the date of the price rise no longer stood beside it. The row's note says it now.
- What an ordinary WebSocket costs stood only in a table. The sentence below it says it too now.

## Add a question

Take one that somebody really asked. Write it the way they said it, put the answer's patterns in `must` and its pages in `pages`, and
run the lint. Keep the test at forty at most: then take an easy one out for each new one.
