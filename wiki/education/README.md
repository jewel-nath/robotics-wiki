# Education

Learn robotics step by step: ten stages from the first program to a robot that learns. Each stage says what to know, which course to take, what to build, and how you see that you are ready.

**Begin today, without money and without a robot.** Never programmed? Type your first lines of Python at [futurecoder](https://futurecoder.io/), then build
what the stage [Computer and Python](computer.md) says. Rather see something move? Turn a servo in a [simulator](https://wokwi.com/projects/new/esp32), with the stage
[Electronics](electronics.md) beside it. A child who cannot type code yet drives a [robot made of blocks](https://vr.vex.com/). Or choose [your way](#ways-through-it).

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
| 7 | [Seeing](seeing.md) | find a thing with a camera and say how far away it is | [OpenCV-Python Tutorials](https://docs.opencv.org/5.x/py_tutorials/py_tutorials.html) | Let the webcam of a laptop find a printed marker of known size and tell from its width in the picture how far away it is, then let a servo turn the camera after it |
| 8 | [Driving](driving.md) | send a robot from room to room | [Build a Mobile Robot with ROS](https://articulatedrobotics.xyz/tutorials/) | Map your rooms with a robot and send it from one to the other, first in simulation and then with a small real base |
| 9 | [Arms](arms.md) | pick a thing up and put it down where you want it | [Robot Academy](https://robotacademy.net.au/) | Pick up a block with an SO-101 arm, first in simulation and then on the table |
| 10 | [Robots That Learn](robot-learning.md) | teach a robot a task instead of programming it | [Imitation Learning on Real-World Robots](https://huggingface.co/docs/lerobot/en/il_robots) | Train a policy that pushes a block in simulation, then teach an SO-101 arm to put a thing into a cup |

**[All 73 courses](courses/README.md)** in one list: books, videos, tutorials and competitions, with level, price and the robot that each needs.

## Ways through it

Take the stages in the order of your way. Nobody needs all of them. When you build a robot of your own, the twelve [playbooks](../../playbooks/README.md) say what comes next; the last line of each way says where to begin.

### A pupil, or somebody who builds for fun

You have little money and want to see something move soon. Build first, and read when something does not work.

1. **[Electronics](electronics.md):** start here: one board, one sensor, one small motor
2. **[Computer and Python](computer.md):** just enough Python to change your own program; Linux can wait
3. **[Mechanics](mechanics.md):** draw the parts that your robot needs; paper tests them before you find a printer
4. **[Motion](motion.md):** make a wheel keep its speed
5. **[Seeing](seeing.md):** print a marker and let the camera of a laptop find it; it costs a sheet of paper
6. **[Arms](arms.md):** build a small arm from printed parts
7. **[Robots That Learn](robot-learning.md):** show the arm a task by hand; it needs no formulas, but a graphics card for some hours

Skip: **Robot Software with ROS 2**, come back when one board is no longer enough; **Simulation**, the stages that you take begin with small simulated builds already; **Driving**, it needs ROS 2; a robot that follows a line does not.

**Then build:** begin with [the first playbook](../../playbooks/requirements.md), and copy a small robot or take a kit: [then most stages are short](../../playbooks/README.md#which-stages-you-need).

### A programmer

You write software already. Learn on simulated robots, and buy or print a finished design when you need a real one.

1. **[Simulation](simulation.md):** start here: a robot on your screen today, without a purchase
2. **[Robot Software with ROS 2](robot-software.md):** how the programs of a robot talk to each other
3. **[Seeing](seeing.md):** an evening with a webcam: where is the thing, and how far away?
4. **[Motion](motion.md):** why a motor does not do at once what the program says
5. **[Driving](driving.md):** maps and paths, first in simulation
6. **[Arms](arms.md):** frames and joint angles; here the mathematics begins
7. **[Robots That Learn](robot-learning.md):** train a policy on a cheap arm
8. **[Electronics](electronics.md):** before you touch a battery: voltage, current, a fuse

Skip: **Computer and Python**, you know it; look only at Linux if you never used it; **Mechanics**, take a design that others have tested.

**Then build:** [a robot in simulation only](../../playbooks/README.md#which-stages-you-need) needs at most five of the twelve stages and no money.

### An electronics engineer

You know circuits and boards. What you lack is the body of a robot, and the software above your firmware.

1. **[Computer and Python](computer.md):** start here: Linux, Git and Python, because every later stage uses them
2. **[Electronics](electronics.md):** only its courses on firmware: Espressif's own tools, an RTOS, and what a chip does with each line of C
3. **[Motion](motion.md):** you know the theory; now write the loop, and keep it on time
4. **[Mechanics](mechanics.md):** enough to print a holder, and to know what a gear costs and gives
5. **[Robot Software with ROS 2](robot-software.md):** ROS 2, and what it expects from your board
6. **[Simulation](simulation.md):** try the program on a robot that cannot burn
7. **[Seeing](seeing.md):** what a camera wants from you: light, a quiet supply and a bus that keeps up
8. **[Driving](driving.md):** if it shall drive
9. **[Arms](arms.md):** if it shall grasp

Skip: **Robots That Learn**, a machine that repeats one motion does not need it.

**Then build:** [Electronics](../../playbooks/electronics.md) and [Firmware](../../playbooks/firmware.md) are your trade; begin with [Requirements](../../playbooks/requirements.md) all the same, and read the gate of [Mechanics](../../playbooks/mechanics.md) with care.

### A mechanical engineer

You can design and build the machine. What you lack is current, firmware and the software that makes it a robot.

1. **[Computer and Python](computer.md):** start here: Linux, Git and Python, because every later stage uses them
2. **[Electronics](electronics.md):** from the first LED to a motor that turns; the next stage needs one
3. **[Motion](motion.md):** you know the theory; now write the loop on a microcontroller
4. **[Mechanics](mechanics.md):** only what printing changes: layers, fits and inserts
5. **[Simulation](simulation.md):** load your CAD and find the mistakes before the workshop does
6. **[Robot Software with ROS 2](robot-software.md):** ROS 2, and a model of your own machine
7. **[Seeing](seeing.md):** where a camera must sit, and how exactly it can measure
8. **[Driving](driving.md):** if it shall drive
9. **[Arms](arms.md):** if it shall grasp

Skip: **Robots That Learn**, a machine that repeats one motion does not need it.

**Then build:** [Requirements](../../playbooks/requirements.md) and [Mechanics](../../playbooks/mechanics.md) will feel familiar; read the gates of [Electronics](../../playbooks/electronics.md), [Firmware](../../playbooks/firmware.md) and [Software](../../playbooks/software.md) with care.

### Somebody who builds with an AI agent

The agent writes the code and the drawings. You decide, build, measure and say when it is wrong, so learn to judge. Its own part of the wiki: [Build with AI](../build-with-ai/README.md).

1. **[Computer and Python](computer.md):** start here: run a program, read an error, and go back with Git
2. **[Simulation](simulation.md):** here the agent can test its own work and break nothing
3. **[Electronics](electronics.md):** the agent cannot hold the multimeter; you can
4. **[Mechanics](mechanics.md):** let it draw the part, then check it: does it print, does it fit?
5. **[Robot Software with ROS 2](robot-software.md):** know the names of things, so that you can ask for them
6. **[Motion](motion.md):** see what a good and a bad step of a motor look like
7. **[Seeing](seeing.md):** it writes the program, you hold the marker and the ruler
8. **[Driving](driving.md):** if it shall drive
9. **[Arms](arms.md):** if it shall grasp

Skip: **Robots That Learn**, add it when the robot does by program what a program can do.

**Then build:** give the agent [the first playbook](../../playbooks/requirements.md) and let it ask you step by step. Each page says what it must not do.
<!-- index:end -->

## Which mathematics you need, and when

Less than you fear, and only when a stage asks for it. Come back here when a formula stops you.

| Mathematics | Learn it from | What a robot does with it | From the stage |
|---|---|---|---|
| Angles, sine and cosine | [Khan Academy](courses/README.md#khan-academy-math) | where a joint holds a weight, and where a wheel has gone | [Mechanics](mechanics.md) |
| Derivative and integral | [Essence of calculus](courses/README.md#essence-of-calculus) | from distance to speed and back; the I and the D of a control loop | [Motion](motion.md) |
| Turns in space | [Visualizing quaternions](courses/README.md#visualizing-quaternions) | the four numbers with which ROS 2 says how a thing is turned | [Robot Software](robot-software.md) |
| Vectors and matrices | [Essence of linear algebra](courses/README.md#linear-algebra-3b1b) | the same point as the camera, the base and the hand see it | [Seeing](seeing.md), then [Arms](arms.md) |
| Chance | [Seeing Theory](courses/README.md#seeing-theory) | how far to believe a sensor; maps and filters | [Driving](driving.md) |
| Learning from mistakes, step by step | [Neural networks](courses/README.md#neural-networks-3b1b) | how a network gets better | [Robots That Learn](robot-learning.md) |

**For one sum you need no course:** each [concept](../concepts/README.md) has its formula, an example and a calculator for the numbers of your robot.

## How this list is kept

- **One course, one row,** in [courses.yaml](courses.yaml): the fields are in [docs/frontmatter.md](../../docs/frontmatter.md#courses). Somebody opened each one and
  read there what it costs, how old it is and whether it needs a robot.
- **One stage, one short page:** [templates/stage.md](../../templates/stage.md). It picks one course to start with and at most two others.
- **The ways** are in [ways.yaml](ways.yaml).
- What waits for a row, and what stays out and why, is in [sources/candidates/education.yaml](../../sources/candidates/education.yaml).
- Stuck with something that does not work? [Find a fault](../guides/find-a-fault.md).
- Kits, boards and robots for a school are a page of their own: [Education, learning boards and kits](../applications/education.md).
