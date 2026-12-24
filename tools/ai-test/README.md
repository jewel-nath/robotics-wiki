# Can an AI find the answer?

Twenty questions that a builder would ask, for example "Which robots move on swerve modules?" or "May I sell a product with these
weights?". Each has an answer that was checked on the pages. An AI agent gets a copy of the wiki and the questions, and nothing else. Two
of the twenty have no answer in the wiki, because saying so is part of the test.

## Run it

It uses your own Claude Code or Codex, signed in, and counts against your plan. A run takes about half a minute.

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

**When to run it:** after a change to `AGENTS.md`, to the lists or to many pages. The lint checks on every push that the twenty answers
still stand on their pages, so the test cannot grow old unnoticed.

## Results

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
run the lint. Keep the test at about twenty: take an easy one out for each new one.
