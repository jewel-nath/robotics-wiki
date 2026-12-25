# Education

Learn robotics step by step: nine stages from the first program to a robot that learns. Each stage says what to know, which course to take, what to build, and how you see that you are ready.

**Begin today, without money and without a robot.** Never programmed? Type your first lines of Python at [futurecoder](https://futurecoder.io/), then build
what the stage [Computer and Python](computer.md) says. Rather see something move? Turn a servo in a [simulator](https://wokwi.com/projects/new/esp32), with the stage
[Electronics](electronics.md) beside it. Or choose [your way](#four-ways-through-it).

<!-- index:start -->
## The path

| # | Stage | Afterwards you can | Start with | Build |
|---|---|---|---|---|
| 1 | [Computer and Python](computer.md) | run and change a robot's program, with Linux, Git, Python and a little C++ | [futurecoder](https://futurecoder.io/) | Run a program that sizes a robot's motors, change it, and keep the change in Git |
| 2 | [Electronics](electronics.md) | read a sensor and drive a small motor from a microcontroller | [Arduino Tutorials](https://toptechboy.com/arduino-lessons/) | A servo that turns away when a hand comes near, first in the browser and then on the table |
| 3 | [Mechanics](mechanics.md) | design a part, print it, and it fits | [New to FreeCAD? Start HERE](https://www.youtube.com/watch?v=KmtqNaGPiiQ) | Draw a holder for a small gear motor, test it on paper, then print it and drive a wheel with it |
| 4 | [Motion](motion.md) | hold the speed of a wheel and the angle of a joint | [Introduction to controls, with tuning exercises](https://docs.wpilib.org/en/stable/docs/software/advanced-controls/introduction/index.html) | Hold the speed of a wheel while you brake it by hand, first a simulated one and then a gear motor with encoder |
| 5 | [Robot Software with ROS 2](robot-software.md) | start a robot in ROS 2 and see it in a viewer | [ROS 2 tutorials](https://docs.ros.org/en/jazzy/Tutorials.html) | Start a simulated TurtleBot3 in ROS 2 and write the program that stops it before a wall |
| 6 | [Simulation](simulation.md) | test a robot before it is built | [MuJoCo tutorial notebook](https://colab.research.google.com/github/google-deepmind/mujoco/blob/main/python/tutorial.ipynb) | Put a two-wheeled robot of your own on a ramp in MuJoCo, and find the torque at which it stands still |
| 7 | [Driving](driving.md) | send a robot from room to room | [Build a Mobile Robot with ROS](https://articulatedrobotics.xyz/tutorials/) | Map your rooms with a robot and send it from one to the other, first in simulation and then with a small real base |
| 8 | [Arms](arms.md) | pick a thing up and put it down where you want it | [Robot Academy](https://robotacademy.net.au/) | Pick up a block with an SO-101 arm, first in simulation and then on the table |
| 9 | [Robots That Learn](robot-learning.md) | teach a robot a task instead of programming it | [Imitation Learning on Real-World Robots](https://huggingface.co/docs/lerobot/en/il_robots) | Train a policy that pushes a block in simulation, then teach an SO-101 arm to put a thing into a cup |

**[All 54 courses](courses/README.md)** in one list: books, videos, tutorials and competitions, with level, price and the robot that each needs.

## Four ways through it

Take the stages in the order of your way. Nobody needs all nine. When you build a robot of your own, the twelve [playbooks](../../playbooks/README.md) say what comes next; the last line of each way says where to begin.

### A pupil, or somebody who builds for fun

You have little money and want to see something move soon. Build first, and read when something does not work.

1. **[Electronics](electronics.md):** start here: one board, one sensor, one small motor
2. **[Computer and Python](computer.md):** just enough Python to change your own program; Linux can wait
3. **[Mechanics](mechanics.md):** draw the parts that your robot needs; paper tests them before you find a printer
4. **[Motion](motion.md):** make a wheel keep its speed
5. **[Arms](arms.md):** build a small arm from printed parts
6. **[Robots That Learn](robot-learning.md):** show the arm a task by hand; it needs no formulas, but a graphics card for some hours

Skip: **Robot Software with ROS 2**, come back when one board is no longer enough; **Simulation**, the stages that you take begin with small simulated builds already; **Driving**, it needs ROS 2; a robot that follows a line does not.

**Then build:** begin with [the first playbook](../../playbooks/requirements.md), and copy a small robot or take a kit: [then most stages are short](../../playbooks/README.md#which-stages-you-need).

### A programmer

You write software already. Learn on simulated robots, and buy or print a finished design when you need a real one.

1. **[Simulation](simulation.md):** start here: a robot on your screen today, without a purchase
2. **[Robot Software with ROS 2](robot-software.md):** how the programs of a robot talk to each other
3. **[Motion](motion.md):** why a motor does not do at once what the program says
4. **[Driving](driving.md):** maps and paths, first in simulation
5. **[Arms](arms.md):** frames and joint angles; here the mathematics begins
6. **[Robots That Learn](robot-learning.md):** train a policy on a cheap arm
7. **[Electronics](electronics.md):** before you touch a battery: voltage, current, a fuse

Skip: **Computer and Python**, you know it; look only at Linux if you never used it; **Mechanics**, take a design that others have tested.

**Then build:** [a robot in simulation only](../../playbooks/README.md#which-stages-you-need) needs at most five of the twelve stages and no money.

### An engineer for mechanics or electronics

You can build the machine. What you lack is the software that makes it a robot.

1. **[Computer and Python](computer.md):** start here: Linux, Git and Python, because every later stage uses them
2. **[Electronics](electronics.md):** if your trade is mechanics; the next stage needs a motor that turns
3. **[Mechanics](mechanics.md):** if your trade is electronics
4. **[Motion](motion.md):** you know the theory; now write the loop on a microcontroller
5. **[Robot Software with ROS 2](robot-software.md):** ROS 2, and a model of your own machine
6. **[Simulation](simulation.md):** load your CAD and find the mistakes before the workshop does
7. **[Driving](driving.md):** if it shall drive
8. **[Arms](arms.md):** if it shall grasp

Skip: **Robots That Learn**, a machine that repeats one motion does not need it.

**Then build:** [Requirements](../../playbooks/requirements.md) and [Architecture](../../playbooks/architecture.md) will feel familiar; read the gates of [Firmware](../../playbooks/firmware.md) and [Software](../../playbooks/software.md) with care.

### Somebody who builds with an AI agent

The agent writes the code and the drawings. You decide, build, measure and say when it is wrong, so learn to judge. Its own part of the wiki: [Build with AI](../build-with-ai/README.md).

1. **[Computer and Python](computer.md):** start here: run a program, read an error, and go back with Git
2. **[Simulation](simulation.md):** here the agent can test its own work and break nothing
3. **[Electronics](electronics.md):** the agent cannot hold the multimeter; you can
4. **[Mechanics](mechanics.md):** let it draw the part, then check it: does it print, does it fit?
5. **[Robot Software with ROS 2](robot-software.md):** know the names of things, so that you can ask for them
6. **[Motion](motion.md):** see what a good and a bad step of a motor look like
7. **[Driving](driving.md):** if it shall drive
8. **[Arms](arms.md):** if it shall grasp

Skip: **Robots That Learn**, add it when the robot does by program what a program can do.

**Then build:** give the agent [the first playbook](../../playbooks/requirements.md) and let it ask you step by step. Each page says what it must not do.
<!-- index:end -->

## How this list is kept

- **One course, one row,** in [courses.yaml](courses.yaml): the fields are in [docs/frontmatter.md](../../docs/frontmatter.md#courses). Somebody opened each one and
  read there what it costs, how old it is and whether it needs a robot.
- **One stage, one short page:** [templates/stage.md](../../templates/stage.md). It picks one course to start with and at most two others.
- **The ways** are in [ways.yaml](ways.yaml).
- What waits for a row, and what stays out and why, is in [sources/candidates/education.yaml](../../sources/candidates/education.yaml).
- Stuck with something that does not work? [Find a fault](../guides/find-a-fault.md).
- Kits, boards and robots for a school are a page of their own: [Education, learning boards and kits](../applications/education.md).
