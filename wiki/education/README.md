# Education

Learn robotics step by step: nine stages from the first program to a robot that learns. Each stage says what to know, which course to take, what to build, and how you see that you are ready.

<!-- index:start -->
## The path

| # | Stage | Afterwards you can | Start with | Build |
|---|---|---|---|---|
| 1 | Computer | run and change a robot's program, with Linux, Git, Python and a little C++ | — | — |
| 2 | Electronics | read a sensor and drive a small motor from a microcontroller | — | — |
| 3 | Mechanics | design a part, print it, and it fits | — | — |
| 4 | Motion | hold the speed of a wheel and the angle of a joint | [Robot Academy](https://robotacademy.net.au/) | — |
| 5 | Robot Software | start a robot in ROS 2 and see it in a viewer | — | — |
| 6 | Simulation | test a robot before it is built | — | — |
| 7 | Driving | send a robot from room to room | — | — |
| 8 | [Arms](arms.md) | pick a thing up and put it down where you want it | [Robot Academy](https://robotacademy.net.au/) | Pick up a block with an SO-101 arm, first in simulation and then on the table |
| 9 | Robots That Learn | teach a robot a task instead of programming it | — | — |

A stage without a link has no page yet.

**[All 5 courses](courses/README.md)** in one list: books, videos, tutorials and competitions, with level, price and the robot that each needs.

## Four ways through it

Take the stages in the order of your way. Nobody needs all nine.

### A pupil, or somebody who builds for fun

You have little money and want to see something move soon. Build first, and read when something does not work.

1. **Electronics:** start here: one board, one sensor, one small motor
2. **Computer:** just enough Python to change your own program; Linux can wait
3. **Mechanics:** draw and print the parts that your robot needs
4. **Motion:** make a wheel keep its speed
5. **[Arms](arms.md):** build a small arm from printed parts
6. **Robots That Learn:** show the arm a task by hand; it needs no formulas

Skip: **Robot Software**, come back when one board is no longer enough; **Simulation**, you have the real robot on the table; **Driving**, it needs ROS 2; a robot that follows a line does not.

### A programmer

You write software already. Learn on simulated robots, and buy or print a finished design when you need a real one.

1. **Simulation:** start here: a robot on your screen today, without a purchase
2. **Robot Software:** how the programs of a robot talk to each other
3. **Motion:** why a motor does not do at once what the program says
4. **Driving:** maps and paths, first in simulation
5. **[Arms](arms.md):** frames and joint angles; here the mathematics begins
6. **Robots That Learn:** train a policy on a cheap arm
7. **Electronics:** before you touch a battery: voltage, current, a fuse

Skip: **Computer**, you know it; look only at Linux if you never used it; **Mechanics**, take a design that others have tested.

### An engineer for mechanics or electronics

You can build the machine. What you lack is the software that makes it a robot.

1. **Computer:** start here: Linux, Git and Python, because every later stage uses them
2. **Motion:** you know the theory; now write the loop on a microcontroller
3. **Robot Software:** ROS 2, and a model of your own machine
4. **Simulation:** load your CAD and find the mistakes before the workshop does
5. **Electronics:** if your trade is mechanics
6. **Mechanics:** if your trade is electronics
7. **Driving:** if it shall drive
8. **[Arms](arms.md):** if it shall grasp

Skip: **Robots That Learn**, a machine that repeats one motion does not need it.

### Somebody who builds with an AI agent

The agent writes the code and the drawings. You decide, build, measure and say when it is wrong, so learn to judge. Its own part of the wiki: [Build with AI](../build-with-ai/README.md).

1. **Computer:** start here: run a program, read an error, and go back with Git
2. **Simulation:** here the agent can test its own work and break nothing
3. **Electronics:** the agent cannot hold the multimeter; you can
4. **Mechanics:** let it draw the part, then check it: does it print, does it fit?
5. **Robot Software:** know the names of things, so that you can ask for them
6. **Motion:** see what a good and a bad step of a motor look like
7. **Driving:** if it shall drive
8. **[Arms](arms.md):** if it shall grasp

Skip: **Robots That Learn**, add it when the robot does by program what a program can do.
<!-- index:end -->

## How this list is kept

- **One course, one row,** in [courses.yaml](courses.yaml): the fields are in [docs/frontmatter.md](../../docs/frontmatter.md#courses). Somebody opened each one and
  read there what it costs, how old it is and whether it needs a robot.
- **One stage, one short page:** [templates/stage.md](../../templates/stage.md). It picks one course to start with and at most two others.
- **The ways** are in [ways.yaml](ways.yaml).
- What waits for a row, and what stays out and why, is in [sources/candidates/education.yaml](../../sources/candidates/education.yaml).
- Kits, boards and robots for a school are a page of their own: [Education, learning boards and kits](../applications/education.md).
