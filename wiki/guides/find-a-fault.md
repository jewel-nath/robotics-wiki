---
type: guide
name: Find a fault
summary: "What to check when a robot does not do what it should: 73 faults in the words of the one who sees them, each with its likely causes in order, the check for each, and what to do."
tags: [safety, ros2, power-design, beginner-friendly]
keywords: [troubleshooting, troubleshoot, debug, problem, not-working, broken, error, symptom, diagnosis, repair, help, why, fault, does-not-work]
question: My robot does not do what it should. What do I check first?
options: []
recommendation: "Look for your symptom below and check its causes from the top: the check that costs nothing comes first. Before you touch anything, take the power off and put the wheels in the air."
evidence: researched
last_verified: 2026-12-28
---

# Find a fault

What you see, what it is likely to be, and how to find out. For your own robot at the bench; an AI agent can search it too.

## Before you touch anything

1. **Power off, battery out,** then hands in. Capacitors keep small motors alive for a moment.
2. **Wheels in the air, arm on its rest,** and somebody at the switch when the power comes back.
3. **A battery that smells, hisses, smokes or swells:** do not touch or carry it. Leave the room and [call the fire service](../lab-tools/safety/lipo-bag-extinguisher.md#using-it). Never charge it again.
4. **Change one thing at a time,** and write down what you did.
5. **Ask what was changed last.** It is the likeliest cause of all.

<!-- index:start -->
**80 faults** in 10 groups.

| Group | What you see |
|---|---|
| [Power and start](#power-and-start) | The robot does not start, nothing happens when I switch it on; The computer or board restarts when the motors move; The whole robot goes dark when it brakes or drives downhill; The fuse blows again and again; A wire, plug or fuse holder gets hot or turns brown; The battery is empty much too soon; The ESP32 does not start, or only with something unplugged |
| [Computer and cables](#computer-and-cables) | The computer does not find the board; "Permission denied" when a program opens the port or camera; After a restart the left arm is the right one, or a device has another name; The board starts anew each time my program connects; Rubbish or lost messages on the serial line; The CAN bus is silent, or goes to "bus off"; A motor or sensor on RS485 does not answer |
| [Motors and wheels](#motors-and-wheels) | The motor hums or twitches but does not turn; A motor or servo gets hot; One wheel turns the wrong way, or the robot spins instead of driving straight; A wheel goes to full speed by itself; The robot keeps moving after the program or connection stops; Motors or servos jump when I switch on; The motors of a drone start when I plug in a charger or a second board; The drone flips over at take-off or shakes in the air; The wheel swings around its speed or buzzes; The robot drives a curve when it should go straight; The robot tips over when it brakes, turns or reaches out |
| [Arms, hands and servos](#arms-hands-and-servos) | No servo answers, or some are missing; One servo blinks red, or the program says "Input voltage error"; A robot dog steps and rocks in place but does not walk forward; A legged robot gets bus errors when it stands up; The arm shakes or trembles; The arm sinks, or does not reach the height it should; The arm falls when the power goes off; All joint angles are wrong after a restart; The hand always lands a few centimetres beside the thing; The gripper reports an error each time it closes on something; MoveIt finds no plan, or every plan fails; MoveIt plans, but the arm does not move |
| [Cameras, lidar and sensors](#cameras-lidar-and-sensors) | The camera is not found or gives no picture; The camera stutters or gives few pictures a second; The picture or detection is seconds behind; The depth picture has holes or wrong distances; The lidar turns, but RViz shows no scan; My I2C sensor is not found, or vanishes while the robot drives; The motion sensor keeps its last values, or gives zeros, after a power cut; The robot thinks that it turns while it stands still; A drone sinks, climbs or misjudges its height as soon as the motors run; A drone wanders although it should hold its place; The talking robot answers its own voice, or stops in the middle of a sentence; The microphone chip answers on I2C, but the recording is silent |
| [ROS 2](#ros-2) | The topic is there, but nothing arrives; My laptop does not see the robot's topics; RViz says "No transform" or shows the robot in pieces; The robot jumps between two places in RViz; A node freezes after it calls a service; I changed the code or a setting, and nothing changes; The controller manager waits for ever, or a controller does not start; The base ignores /cmd_vel; It works in my terminal but not as a service at start-up |
| [Maps and driving](#maps-and-driving) | The robot drifts away from its place on the map; The map has double or bent walls; Nav2 does not start, or stops after a minute; The robot sees obstacles that are not there; The robot brushes corners or drives into things; The robot swings left and right on its way, or creeps at the goal |
| [Learned policies](#learned-policies) | The trained policy moves strangely or does nonsense; The network is right on the PC and gives nonsense on the Jetson, without an error; The training looks good, but the robot fails; The arm stops for a moment again and again while the policy runs; It works in simulation but not on the robot; Training or the model stops with "out of memory" |
| [Simulation and models](#simulation-and-models) | The robot explodes, shakes or flies away in simulation; The robot falls through the floor in simulation; The robot is invisible, huge or tiny in the viewer; The simulated robot does not move; The parked robot creeps, or slips on the simulated floor; The simulation runs much slower than real time |
| [Printed parts and circuit boards](#printed-parts-and-circuit-boards) | A printed part breaks, bends or gets soft; Screws come loose, and the robot rattles; My own circuit board does not work; Wi-Fi is good on the desk and bad in the robot |

## Power and start

### The robot does not start, nothing happens when I switch it on

**Danger:** Look for a warm part or a smell first. Take the battery off before you touch a wire.

1. **The emergency stop is still pressed, or the pack has switched itself off.** Check: Turn the red button until it comes out. Measure the pack at its plug: 0 V means that its protection is open. Do: Charge the pack; many protections wake up only on the charger.
2. **A fuse has blown.** Check: Battery off, then measure through the fuse with the meter's beeper. Do: Find the short first, then put in the same size. A larger fuse lets the wire burn.
3. **A plug is loose or its wires are reversed.** Check: Compare plus and minus at each board with the meter, before the board is plugged in. Do: Crimp again. A board without protection that got reversed wires is probably lost.

More: [BMS boards](../components/power/bms.md), [Fuses and fuse boxes](../components/power/fuse.md), [Size the power and the emergency stop](size-the-power-and-the-emergency-stop.md), [ODrive motor controllers](../components/motor-drivers/odrive.md).

### The computer or board restarts when the motors move

1. **Motors and computer share one converter, and the start of a motor pulls it down.** Check: Lift the wheels or take the load off. If it stops, it is the supply. Do: Give the computer its own converter, and the servos theirs.
2. **The converter is too small, or gives less than 5 V under load.** Check: Measure at the computer's own pins while everything runs. Do: A converter with more reserve, short thick wires. A Raspberry Pi 5 wants 5 A.
3. **The battery is empty, cold or too weak for the peak.** Check: Measure its voltage while the motors start. Do: Charge it, or take a pack that gives the peak current.
4. **One cell and a linear regulator: the cell sags below what the regulator needs.** Check: Does it restart only at high power? Log the reason of the reset. Do: A buck-boost converter for the 3.3 V. Do not switch the reset off.

More: [Voltage converters](../components/power/voltage-converter.md), [Raspberry Pi 5](../components/computers/raspberry-pi.md), [Espressif ESP32-S3](../components/microcontrollers/espressif-esp32-s3.md), [Battery, run time and peak current](../concepts/battery-run-time-and-peak-current.md).

### The whole robot goes dark when it brakes or drives downhill

**Danger:** A robot without power may not brake at all. Test on flat ground, with a rope.

1. **Braking motors push energy into a full battery, and its protection opens.** Check: Does it happen only with a full pack? Then it is this. Do: Charge a little less, brake more gently, or add a brake resistor.
2. **A start or a blocked motor takes more than the protection allows.** Check: Does it happen when it speeds up or gets stuck? Compare the peak with the pack's limit. Do: Lower the current limit in the driver, or take a pack with a higher one.

More: [BMS boards](../components/power/bms.md), [Size the power and the emergency stop](size-the-power-and-the-emergency-stop.md), [Damiao DM-J joint motors](../components/motors/damiao-dm-j.md).

### The fuse blows again and again

**Danger:** Never bridge a fuse and never put in a larger one. That is how robots burn.

1. **A short: a strand of wire, a crushed cable, a board that lies on metal or carbon fibre.** Check: Battery off, all branches unplugged. Measure each one, then plug in one at a time. Do: Mend the branch that blows it.
2. **The branch takes more than planned.** Check: Add up the motors of this branch, blocked, and compare. Do: Split the branch, or take a larger wire and then a larger fuse.
3. **The fuse sits in a hot box, where it blows earlier.** Check: Feel the box after ten minutes. Do: Move it into cool air, or count with less.

More: [Fuses and fuse boxes](../components/power/fuse.md), [Wire, voltage drop and fuse](../concepts/wire-voltage-drop-and-fuse.md), [Frames, sheets, screws and inserts](../components/mechanical/frame-fastener.md).

### A wire, plug or fuse holder gets hot or turns brown

**Danger:** Switch off at once. If the battery smells, hisses, smokes or swells, do not carry it. Leave and call the fire service.

1. **A bad crimp or a loose blade.** Check: Battery off, cool down, then pull at each wire. Do: New crimp or new holder. A brown one goes into the bin.
2. **The wire is too thin, or lies in a bundle.** Check: Run the calculator wire_and_fuse.py with your current and length. Do: The next thicker wire, or two branches.
3. **The plug is used above what its maker gives.** Check: Look up the plug: 35 A for an XT60 with 12 AWG wire. Do: A larger plug.

More: [Wire, voltage drop and fuse](../concepts/wire-voltage-drop-and-fuse.md), [Fuses and fuse boxes](../components/power/fuse.md), [Power plugs and wire](../components/power/power-connector.md).

### The battery is empty much too soon

1. **Arms that hold themselves up, or a computer that never rests, take more than thought.** Check: A watt meter in the battery lead, over an hour of real work. Do: Rest the arms on a stand, dim what is not needed, or a larger pack.
2. **The protection opens early because one cell is lower than the others.** Check: Measure the cells at the balance plug, one after the other. Do: Charge with a balance charger. A cell that stays low means a new pack.
3. **The voltage sags under load, most of all when the pack is cold or old.** Check: Compare the voltage at rest and while driving. Do: Warm it up, or plan with less.

More: [Battery, run time and peak current](../concepts/battery-run-time-and-peak-current.md), [BMS boards](../components/power/bms.md), [Batteries](../components/power/battery.md).

### The ESP32 does not start, or only with something unplugged

1. **A part on a pin that is read at reset: 0, 3, 45 or 46 on the S3; 0, 2, 5, 12 or 15 on the old ESP32.** Check: Unplug everything from these pins and start again. Do: Move the part to another pin.
2. **On the S3 an analog pin lies between 1.4 and 2.0 V at the start: a joystick or a battery divider.** Check: Start with it unplugged. Do: Power that part from a pin after the start.
3. **The supply rises too slowly from the battery, though USB works.** Check: Press reset once the battery is on. Now it runs? Do: A voltage supervisor on the pin EN.

More: [Espressif ESP32-S3](../components/microcontrollers/espressif-esp32-s3.md), [Classic ESP32](../components/microcontrollers/espressif-esp32.md), [skill pcb-esp32-board](../../skills/pcb-esp32-board/SKILL.md).

## Computer and cables

### The computer does not find the board

1. **The cable only charges.** Check: Try a cable that has moved files before. Do: Mark the good ones.
2. **The driver of its USB chip is missing: CP210x, FTDI or CH340.** Check: Unplug and plug in: does the list of devices change, or `sudo dmesg` say something? Do: Install the driver of the chip that stands on the board.
3. **The program on the chip has taken over the USB port.** Check: Hold BOOT, press and release RESET: does the port appear? Do: Flash it in this state.

More: [Classic ESP32](../components/microcontrollers/espressif-esp32.md), [skill pcb-esp32-board](../../skills/pcb-esp32-board/SKILL.md), [skill fw-mcu](../../skills/fw-mcu/SKILL.md).

### "Permission denied" when a program opens the port or camera

1. **Your user is not in the group: dialout for ports, video for cameras.** Check: `id` shows your groups. Do: Add the group, then log out and in.
2. **It works in the terminal but not in the service, which started before the group was added.** Check: Compare `id robot` with when the service started. Do: Restart the service.

More: [skill ops-bringup](../../skills/ops-bringup/SKILL.md), [skill perception-camera](../../skills/perception-camera/SKILL.md).

### After a restart the left arm is the right one, or a device has another name

**Danger:** Two swapped arms move into each other. Keep your hand at the switch at the first start.

1. **Linux gives the number to whoever is found first.** Check: `ls -l /dev/serial/by-id` shows the lasting names. Do: Use these names, or a udev rule with the serial number of each adapter.

More: [Servo adapters](../components/motor-drivers/servo-adapter.md), [skill ops-bringup](../../skills/ops-bringup/SKILL.md), [skill fw-mcu](../../skills/fw-mcu/SKILL.md).

### The board starts anew each time my program connects

1. **Opening the port pulls the board's reset line.** Check: Open it with a terminal program: the board says hello again? Do: Wait for its first message before you send, or switch the automatic reset off in the hardware.

More: [skill fw-serial-can](../../skills/fw-serial-can/SKILL.md), [skill fw-mcu](../../skills/fw-mcu/SKILL.md).

### Rubbish or lost messages on the serial line

1. **Both ends have different speeds.** Check: Compare the baud rate in both programs. Do: The same number on both sides.
2. **No common ground between the boards.** Check: Battery off: is there a wire from ground to ground? Do: Join the grounds.
3. **Two programs write on one line, such as a debug print on the port of micro-ROS.** Check: Search the firmware for prints on this port. Do: Debug on another port.
4. **The receiver is too slow and drops bytes.** Check: Lower the speed: does it get better? Do: Receive by interrupt or DMA into a ring buffer.

More: [skill fw-serial-can](../../skills/fw-serial-can/SKILL.md), [skill fw-rtos-micro-ros](../../skills/fw-rtos-micro-ros/SKILL.md).

### The CAN bus is silent, or goes to "bus off"

1. **Only one device is on the bus, so nobody confirms its messages.** Check: Count what is switched on and wired: at least two? Do: Switch on the second one.
2. **Different bit rates.** Check: `ip -details link show can0`, and the setting of the motor. Do: One number for all.
3. **The ends have no resistor, or there are too many.** Check: Power off, measure between the two wires: 60 ohm is right, 120 means one is missing, 40 means one too many. Do: One of 120 ohm at each end, none in the middle.
4. **The adapter is no real SocketCAN device, or the board's crystal is entered wrongly.** Check: Read the number on the crystal: 8 or 12 MHz. Do: The right number in config.txt, or another adapter.

More: [skill fw-serial-can](../../skills/fw-serial-can/SKILL.md), [CAN adapters and transceivers](../components/communication/can.md).

### A motor or sensor on RS485 does not answer

1. **The two wires A and B are swapped; makers do not agree on the names.** Check: Swap them; it does no harm. Do: Leave them so, and mark them.
2. **Two devices have the same number, as new ones do.** Check: Connect one alone. Do: Give each its own number, one by one.
3. **It speaks another protocol, or the check sum is of the wrong kind.** Check: Look in its manual for Modbus and the kind of CRC. Do: Use a Modbus library in place of your own frames.

More: [RS485 adapters and transceivers](../components/communication/rs485.md), [skill fw-serial-can](../../skills/fw-serial-can/SKILL.md).

## Motors and wheels

### The motor hums or twitches but does not turn

**Danger:** Switch off within seconds. A blocked motor burns.

1. **Something blocks it: gear, rubbing part, hair round the axle.** Check: Power off, then turn the wheel or joint by hand. Do: Free it.
2. **It gets too little power: a weak battery, or a driver that eats the voltage. An L298N leaves about 4 V of 6.** Check: Measure at the motor while it hums. Do: A better driver, or a fuller battery.
3. **The load is more than it can move.** Check: Try it without load, then run drive_motor.py or arm_joint.py. Do: More gear ratio or a larger motor.

More: [Small DC gear motors](../components/motors/dc-gear-motor.md), [DC motor drivers](../components/motor-drivers/dc-motor-driver.md), [Size a drive motor](../concepts/size-a-drive-motor.md), [Size the joint of an arm](../concepts/size-an-arm-joint.md).

### A motor or servo gets hot

**Danger:** Do not touch it to find out. Switch off and wait.

1. **It holds a load without a rest, such as an arm stretched out or a gripper that presses too hard.** Check: Is it hot after standing still? Then it is the holding. Do: Rest pose, a spring or brake; let the gripper aim just below the width of the thing.
2. **It runs above its rated torque; the big number in the shop is only for seconds.** Check: Read its current and compare with the rated one, or run motor_heat.py. Do: Set the driver's limit to the rated current, or take a larger motor.
3. **It rubs, or sits in a closed plastic body.** Check: Turn it by hand without power; look for air holes. Do: Free it, give it air or a metal plate.

More: [Motor heat](../concepts/motor-heat.md), [skill manip-grasping](../../skills/manip-grasping/SKILL.md), [Damiao DM-J joint motors](../components/motors/damiao-dm-j.md).

### One wheel turns the wrong way, or the robot spins instead of driving straight

**Danger:** Put the robot on a block, wheels in the air, until every direction is right.

1. **The motor sits mirrored or its two wires are swapped.** Check: Command each wheel alone, forwards. Do: Turn the sign at one place only: in the driver, or by swapping the two wires.
2. **The axis of one wheel is turned round in the robot model.** Check: In the URDF both wheels need the same axis. Do: Mend the `axis`.
3. **The encoder counts backwards, so the control pushes the wrong way.** Check: Turn the wheel forwards by hand: do the counts go up? Do: Swap A and B of the encoder, or its sign.

More: [skill ros2-robot-description](../../skills/ros2-robot-description/SKILL.md), [skill ros2-control](../../skills/ros2-control/SKILL.md), [PID control](../concepts/pid-control.md).

### A wheel goes to full speed by itself

**Danger:** Hit the emergency stop. Test again only with the wheels in the air.

1. **The motors had no power for a while, a program went on asking for speed, and the control filled up.** Check: Does it happen only when the motor power comes back, such as after the emergency stop? Do: Stop the programs before you press start. In the firmware, limit the sum and clear it while the motors have no power.
2. **The encoder counts the wrong way, so the control adds power to every error.** Check: Without power, turn by hand and compare the sign with the command. Do: Turn one of the two signs.
3. **The encoder gives nothing: a wire is off.** Check: Turn by hand and watch the counts. Do: Mend the plug, and let the program stop at full power without counts.
4. **The program stands at a breakpoint while the timers go on.** Check: Does it happen only while debugging? Do: Motor power off when you debug.

More: [PID control](../concepts/pid-control.md), [linorobot2](../software/navigation/linorobot2.md), [Small DC gear motors](../components/motors/dc-gear-motor.md), [skill fw-mcu](../../skills/fw-mcu/SKILL.md).

### The robot keeps moving after the program or connection stops

**Danger:** This is the fault that hurts people. Do not use the robot before it is mended.

1. **The motor board keeps the last command and has no time limit.** Check: Wheels in the air, drive slowly, pull the plug of the computer: it must stop by itself. Do: A time limit in the firmware or motor driver, fed only by valid commands.
2. **The controller's time limit is switched off.** Check: `ros2 param get /diff_drive_controller cmd_vel_timeout`: 0.0 means off. Do: Set it, such as 0.5 s, and test it.
3. **The stop is a topic or a button in an app.** Check: Switch the computer off: does the button still stop it? Do: A switch that cuts the motors' power, whatever the computer does.

More: [skill arch-safety](../../skills/arch-safety/SKILL.md), [skill fw-mcu](../../skills/fw-mcu/SKILL.md), [skill ros2-web-bridge](../../skills/ros2-web-bridge/SKILL.md), [Emergency stop parts](../components/power/emergency-stop.md).

### Motors or servos jump when I switch on

**Danger:** Keep hands and faces away from the arm when the power comes on.

1. **The pin that switches the motor on floats while the board starts.** Check: Does it also twitch while you flash the board? Do: A resistor that pulls the pin to off, and a pin that is not read at reset.
2. **A hobby servo runs to whatever the first pulse says.** Check: Switch on the servo power a second after the board. Do: Send the resting angle first, then switch its power on.
3. **The controller starts with an old target.** Check: Print the first command after activation. Do: Set the command to the measured position in `on_activate`.

More: [skill fw-mcu](../../skills/fw-mcu/SKILL.md), [Hobby PWM servos](../components/motors/pwm-servo.md), [skill ros2-control](../../skills/ros2-control/SKILL.md), [skill pcb-esp32-board](../../skills/pcb-esp32-board/SKILL.md).

### The motors of a drone start when I plug in a charger or a second board

**Danger:** Propellers off, or the battery unplugged, before any cable goes in.

1. **The program holds its motors still only when it sees a computer on USB, and a charger is none.** Check: Does it stay still on the computer and start on the charger? Do: Unplug the battery first. Arm only by a command, never by the kind of supply.
2. **A board that was plugged on pulls the motor pin up.** Check: Take it off. Measure the gate of the transistor: more than 0.5 V is too much. Do: 1 kΩ instead of 10 kΩ from that gate to ground.

More: [Motors for small drones](../components/motors/small-drone-motor.md), [SparrowFlight](../robots/sparrowflight.md), [Test a small drone before it flies free](test-a-small-drone.md).

### The drone flips over at take-off or shakes in the air

**Danger:** Glasses on. Do the first tests on four short strings, not in the free air.

1. **A motor or a propeller sits at the wrong corner or turns the wrong way.** Check: Propellers off: turn on one motor at a time and compare with the drawing. Then compare each propeller. Do: Swap the propellers, or the two wires of the motor.
2. **The motion sensor is read too slowly, or its axes are turned.** Check: Print the real readings a second. Tilt the drone by hand: do the right two motors speed up? Do: Correct the setting or the axes before any gain.
3. **Loose motors, or a derivative without a filter.** Check: Move each motor in its seat. Look at the log for a fast tremble. Do: A piece of tape in the seat; a low-pass filter on the D part.
4. **The gains are too high for the lag of the motors.** Check: Halve P and D: does it get calmer? Do: Tune one axis on a rod, then in the air.

More: [Test a small drone before it flies free](test-a-small-drone.md), [PID control](../concepts/pid-control.md), [Flix](../robots/flix.md).

### The wheel swings around its speed or buzzes

1. **The gain P is too high.** Check: Halve it. Do: Raise it again slowly until it just does not buzz; add the rest with feed forward.
2. **Two loops fight, one in the motor and one in your program.** Check: Does the motor driver control the speed already? Do: Keep one.
3. **Too few counts of the encoder at low speed.** Check: Print the counts of each step: only 0, 1 and 2? Do: A slower loop, a finer encoder, or no crawling.

More: [PID control](../concepts/pid-control.md), [Hoverboard hub motor](../components/motors/hoverboard-hub-motor.md), [skill ros2-control](../../skills/ros2-control/SKILL.md).

### The robot drives a curve when it should go straight

1. **The two wheels differ in size, pressure or load.** Check: Push it straight by hand and compare the counts of both wheels. Do: Measure each wheel by driving 3 m and enter its real size.
2. **No control of speed: both get the same power, not the same speed.** Check: Do the counts per second differ while it drives? Do: Close the loop with the encoders.
3. **A caster drags or has hair in it.** Check: Turn it by hand. Do: Clean it or change it.

More: [Wheels and odometry](../concepts/wheels-and-odometry.md), [Wheels and casters](../components/mechanical/wheel-caster.md), [PID control](../concepts/pid-control.md).

### The robot tips over when it brakes, turns or reaches out

**Danger:** Two people hold it, or a rope catches it, until this is mended.

1. **Its mass is too high for its width in the worst pose: lift up, arm out, load in the hand.** Check: Run tipping.py for this pose, in each direction. Do: Battery low and in the middle, wider wheels, a limit for the lift while driving.
2. **It brakes too hard.** Check: Compare the braking with the limit from the calculator. Do: A lower limit for the acceleration. Test the emergency stop apart: it does not ask the software.

More: [Tipping and braking](../concepts/tipping-and-braking.md), [Choose a base and its motors](choose-a-base-and-its-motors.md).

## Arms, hands and servos

### No servo answers, or some are missing

1. **The servo supply is off; USB alone feeds only the adapter.** Check: Does a servo's light blink when you switch on? Do: Switch on the 12 V or 7.4 V supply.
2. **All new servos have the same number.** Check: Connect one alone. Do: Give each its own number, one by one.
3. **The jumpers of the adapter are wrong, or the speed differs.** Check: Waveshare's adapter wants its jumpers on B. Do: Set the jumpers, then the same speed for all.
4. **A USB hub lies between.** Check: Plug the adapter into the computer itself. Do: Leave out the hub.

More: [Servo adapters](../components/motor-drivers/servo-adapter.md), [Feetech STS3215 and its family](../components/motors/feetech-sts3215.md).

### One servo blinks red, or the program says "Input voltage error"

**Danger:** Pull the plug of the supply at once. The servos that do not complain may be on the wrong voltage too.

1. **A 12 V supply feeds servos for 7.4 V, such as the leader arm of an SO-101.** Check: Read the label of the supply, and measure at its plug before it goes in. Do: 5 V for the leader, 12 V only for the 12 V servos. Red tape on the 12 V supply.
2. **The voltage falls too low, and at the last servo first.** Check: Measure at the last servo while the arm moves. Some want at least 5 V. Do: A supply of its own for each arm, with more reserve, and short cables.

More: [Feetech STS3215 and its family](../components/motors/feetech-sts3215.md), [Parts for a desk arm](parts-for-a-desk-arm.md).

### A robot dog steps and rocks in place but does not walk forward

1. **The servo speeds up too gently: a Feetech STS3215 as delivered ramps at 7.7 rad/s².** Check: Hang the robot up and order a step of 0.3 rad. Does it take about a third of a second? Do: Registers 85, then 41, to 0, then measure again; or PWM mode with your own position loop.
2. **The joints reach only part of the way that they are told.** Check: Log order and angle of one knee while it walks, and lay the curves over each other. Do: Fewer steps a second, shorter steps, or a faster servo.
3. **The feet slip.** Check: Film the feet from the side, on a rubber mat and on the floor. Do: Soft feet with grooves. Then limit the torque: feet that grip load the hips more.
4. **The reward pays for stepping, not for getting ahead.** Check: Does it step in place in the simulator too? Do: Pay for a lifted foot only while the robot follows its speed.

More: [Feetech STS3215 and its family](../components/motors/feetech-sts3215.md), [Work out a leg](../concepts/work-out-a-leg.md), [Train a robot to walk or balance](train-a-robot-to-walk-or-balance.md).

### A legged robot gets bus errors when it stands up

**Danger:** Hold the robot or hang it up. It can fall while it rises.

1. **The battery sags when all servos pull at once, and their answers come back broken.** Check: Is it well with a full pack and bad at half? Measure the voltage at the last servo while it rises. Do: A cell made for high current, short thick wires, and a slower rise.
2. **A plug of the chain is loose or worn.** Check: Is it always the same servo? Move its plug with the robot hung up. Do: A new lead, and a cable for each leg from one middle point.
3. **The answers are long, and one servo talks into the next.** Check: Read 8 bytes in place of 15. Are the errors gone? Do: Read the current only when you need it, and ask again for the one servo that failed.

More: [Battery, run time and peak current](../concepts/battery-run-time-and-peak-current.md), [How fast a bus is](../concepts/how-fast-a-bus-is.md), [Feetech STS3215 and its family](../components/motors/feetech-sts3215.md).

### The arm shakes or trembles

1. **The supply sags when several joints work.** Check: Measure the servo voltage while it shakes; six blocked STS3215 ask for 16 A. Do: A supply for each arm, and thicker wires.
2. **The control asks too seldom or too irregularly.** Check: Time a thousand rounds of the bus and look at the slowest one. Do: Read all servos in one message, set the latency of an FTDI adapter to 1 ms.
3. **Gains too high, or play in the gears.** Check: Hold the hand of the arm, power off: how far does it move? Do: Lower P, tighten the screws, or accept it: cheap gears have play.

More: [Feetech STS3215 and its family](../components/motors/feetech-sts3215.md), [How fast a bus is](../concepts/how-fast-a-bus-is.md), [skill ros2-control](../../skills/ros2-control/SKILL.md).

### The arm sinks, or does not reach the height it should

1. **The load or the reach is too much for the shoulder.** Check: Run arm_joint.py with the arm stretched out. Do: A lighter hand, a shorter reach, a spring, or a larger motor.
2. **The servo runs at the wrong voltage: 7.4 V in place of 12 V.** Check: Read the label and measure. Do: The supply that the label asks for; the other way round destroys it.
3. **The servo's P is low: LeRobot sets 16, half of what Feetech delivers.** Check: Is the error always downwards? Run servo_sag.py. Do: Raise P step by step until the arm shakes, then go back one step; or shift the goal by the sag.
4. **The control has no push against gravity.** Check: Is the error still downwards with a high P? Do: Add gravity compensation or a little I.

More: [Why a servo arm sags](../concepts/why-a-servo-arm-sags.md), [Size the joint of an arm](../concepts/size-an-arm-joint.md), [Feetech STS3215 and its family](../components/motors/feetech-sts3215.md), [PID control](../concepts/pid-control.md).

### The arm falls when the power goes off

**Danger:** Hold the arm, or put it on its rest, before you switch off.

1. **Most servos and joint motors have no brake.** Check: Power off, held by hand: does it turn easily? Do: A rest position before every stop, a spring, or a brake at the shoulder.
2. **The emergency stop cuts arm and all at once.** Check: Ask what the arm holds and over whom. Do: Plan it: what moves after the stop?.

More: [ROBOTIS Dynamixel X series](../components/motors/robotis-dynamixel-x.md), [Damiao DM-J joint motors](../components/motors/damiao-dm-j.md), [Size the power and the emergency stop](size-the-power-and-the-emergency-stop.md).

### All joint angles are wrong after a restart

**Danger:** Do not start a policy or a saved motion with wrong angles.

1. **Another name for the robot, so another calibration file is read.** Check: Compare `--robot.id` with the one used at the calibration. Do: The same id at calibration, recording, training and running.
2. **The servo was turned by more than its sensor sees, or its horn was put on again.** Check: Bring the arm into the middle pose and read the numbers. Do: Calibrate again.

More: [skill learn-robot-learning](../../skills/learn-robot-learning/SKILL.md).

### The hand always lands a few centimetres beside the thing

1. **The error is always the same: the camera's place or the size of the printed tag is wrong.** Check: Touch a known point five times and note the miss. Do: Measure the tag where black meets white, then calibrate hand and eye again.
2. **The zero of a joint is wrong. LeRobot takes the middle of the range that your hand recorded; an elbow was found 7° off.** Check: Set all joints to zero: does the arm stand as in the drawing of its model, forearm level? Do: Fit one offset for that joint together with the camera's place.
3. **The picture's frame is mixed up with the camera's body.** Check: Is the point turned by 90° in RViz? Do: Use the optical frame.
4. **The thing moves, or the picture is old.** Check: Does the miss grow with the speed? Do: Slow down near the thing, and measure the delay.

More: [skill manip-grasping](../../skills/manip-grasping/SKILL.md), [skill perception-camera](../../skills/perception-camera/SKILL.md), [Delay from the policy to the motor](../concepts/delay-from-policy-to-motor.md).

### The gripper reports an error each time it closes on something

1. **The controller takes the stop at the thing for a failure.** Check: Does it succeed when it closes on nothing? Do: `allow_stalling: true`, and judge the grasp by the position.
2. **The tolerance is too wide or too narrow for the travel.** Check: Compare `goal_tolerance` with the travel in metres; 0.01 is a lot. Do: A few percent of the travel.
3. **The hardware gives no speed to the controller.** Check: Look for "Expected 1 velocity state interface". Do: Give out the speed from the difference of positions.

More: [skill manip-grasping](../../skills/manip-grasping/SKILL.md).

### MoveIt finds no plan, or every plan fails

1. **No limit for the acceleration is set.** Check: Read the first error: "No acceleration limit was defined". Do: Set one for each joint in joint_limits.yaml.
2. **The arm touches itself or a thing in the scene, by the model.** Check: Look at the red parts in RViz. Do: Mend the list of allowed contacts, or move the thing.
3. **The goal is out of reach, or asks a turn of the hand that an arm of five joints cannot make.** Check: Run inverse_kinematics.py, or ask for the place alone. Do: Another goal, or a goal without the full direction.

More: [skill manip-moveit2](../../skills/manip-moveit2/SKILL.md), [Forward and inverse kinematics](../concepts/forward-and-inverse-kinematics.md), [Choose an arm motion planner](choose-an-arm-motion-planner.md).

### MoveIt plans, but the arm does not move

1. **The names of the controllers or joints differ between two files.** Check: Compare moveit_controllers.yaml with ros2_controllers.yaml. Do: The same names in both.
2. **The controller is not active.** Check: `ros2 control list_controllers`. Do: Start it, and read the first error of the controller manager.
3. **The arm has sunk since the plan was made.** Check: Look for "start point deviates". Do: Plan just before you move.

More: [skill manip-moveit2](../../skills/manip-moveit2/SKILL.md), [skill ros2-control](../../skills/ros2-control/SKILL.md).

## Cameras, lidar and sensors

### The camera is not found or gives no picture

1. **Another program has it.** Check: Close all others, or restart. Do: One program opens it, the others listen to the topic.
2. **The wrong number: one camera makes several `/dev/video`.** Check: `v4l2-ctl --list-devices`. Do: The name under /dev/v4l/by-id.
3. **A depth camera on a USB 2 port or cable, or without its udev rules.** Check: `lsusb -t` shows the speed. Do: A USB 3 port and cable, then the maker's rules.
4. **A new Raspberry Pi Camera Module 2 has another sensor since November 2026.** Check: Read the name on the board: IMX355? Do: Update the system fully.

More: [skill perception-camera](../../skills/perception-camera/SKILL.md), [Raspberry Pi cameras](../components/sensors/raspberry-pi-camera.md).

### The camera stutters or gives few pictures a second

1. **Raw pictures are too much for USB.** Check: Try 640 x 480: does it run? Do: Let the camera send MJPEG, or give each camera its own USB controller.
2. **Raw pictures go over Wi-Fi.** Check: Look at it on the robot itself: is it smooth there? Do: Send the compressed topic.
3. **It is dark, and the camera takes longer for each picture.** Check: Put a lamp on it. Do: More light, or a fixed short exposure.
4. **The computer is busy or too hot.** Check: `htop`, or `tegrastats` on a Jetson. Do: Smaller pictures, a fan, the right power mode.

More: [skill perception-camera](../../skills/perception-camera/SKILL.md), [skill learn-edge-deployment](../../skills/learn-edge-deployment/SKILL.md), [NVIDIA Jetson](../components/computers/nvidia-jetson-orin.md).

### The picture or detection is seconds behind

1. **Old pictures wait in a queue before a slow program.** Check: `ros2 topic delay` on the picture and on the result. Do: Keep only the newest: best effort, depth 1.
2. **The model is too slow for this computer.** Check: Time it alone, then with everything running. Do: A smaller model, or run it on another computer.

More: [skill perception-camera](../../skills/perception-camera/SKILL.md), [skill learn-edge-deployment](../../skills/learn-edge-deployment/SKILL.md), [Delay from the policy to the motor](../concepts/delay-from-policy-to-motor.md).

### The depth picture has holes or wrong distances

1. **Blank walls, dark cloth, glass or shiny things give the camera nothing to match.** Check: Hold a newspaper there: does the hole close? Do: Another angle, or a second sensor.
2. **Sunlight drowns the camera's dots.** Check: Close the curtain. Do: Shade, or a camera made for outdoors.
3. **The numbers are in millimetres and are read as metres.** Check: Is everything wrong by the same factor? Do: Divide by 1000.

More: [RealSense D400 depth cameras](../components/sensors/realsense-d400.md), [skill perception-camera](../../skills/perception-camera/SKILL.md), [What a camera sees](../concepts/what-a-camera-sees.md).

### The lidar turns, but RViz shows no scan

1. **RViz asks for a safer delivery than the driver gives.** Check: `ros2 topic hz /scan` runs while RViz is empty. Do: Set Reliability to Best Effort in RViz.
2. **The frame of the lidar is not in the robot model.** Check: RViz says "No transform from [laser]". Do: One name in both: the driver's frame and the link.
3. **The driver from apt is too old for an RPLIDAR C1, S2, S3 or T1.** Check: Does the driver stop at its start? Do: Build Slamtec's branch ros2.

More: [skill perception-lidar](../../skills/perception-lidar/SKILL.md), [skill ros2-core](../../skills/ros2-core/SKILL.md).

### My I2C sensor is not found, or vanishes while the robot drives

**Danger:** Is the sensor hot? Pull the power at once. Plus and ground are probably swapped, or it gets 5 V and is made for 3.3 V.

1. **The plug is loose, or its wires lie in another order than on the board.** Check: Power off. Compare the letters beside both plugs: ground, plus, SDA, SCL. Then run an I2C scanner and move the cable a little. Do: The right cable for this pair of plugs. Tie it down beside the plug, or take one with a lock.
2. **Two sensors have the same address.** Check: Plug in one at a time, power off between. Does the scanner show the same address for each, and only one address for both together? Do: Change the address on one, or put a multiplexer between.
3. **The cable is long, or lies beside motor cables.** Check: Set the bus to 100 kHz. Does it work now, or only while the motors stand? Do: Stay at 100 kHz, shorten the cable and lay it away from the motors. For more than a metre take CAN or RS485.
4. **One sensor holds the whole bus down after a disturbance.** Check: All sensors are silent at once, and a power cycle brings them back. Do: Let the program notice it and stop the motors. Put a hot-swap buffer such as the TCA4307 before the far sensor.

More: [Plugs for sensors](../components/communication/sensor-plug.md), [Distance, line, cliff and colour sensors](../components/sensors/distance-sensor.md).

### The motion sensor keeps its last values, or gives zeros, after a power cut

**Danger:** A robot that balances by old values falls. Stop the motors when the sensor is silent.

1. **The sensor lost its power and the board did not: it must be set up again.** Check: Cut the motor supply while the board stays on USB. Do the readings still move when you tilt it? Do: Set the sensor up again when all values are zero or stand still; gravity is never zero.
2. **The program keeps the last reading and calls it valid.** Check: Print the age of each reading beside it. Do: Refuse what is older than a few rounds, about 30 ms, and fold the legs.
3. **The I2C line stalls while the servos work.** Check: Is it good while the robot stands and bad while it walks? Do: The serial or SPI plug of the sensor, and its wires away from those of the servos.

More: [Motion sensors](../components/sensors/imu.md).

### The robot thinks that it turns while it stands still

1. **The gyro still warms up or was not zeroed.** Check: Let it lie still for some minutes and watch. Do: Zero it at each start, standing still.
2. **The filter takes the pull of the earth for a movement.** Check: Leave the acceleration out: is it quiet now? Do: Use only the turning rate of the IMU until its axes are tested.
3. **Two sources of the heading disagree.** Check: Switch one off. Do: One gives the angle, the other only its change.

More: [skill perception-slam](../../skills/perception-slam/SKILL.md), [Motion sensors](../components/sensors/imu.md), [Joining sensors with a Kalman filter](../concepts/kalman-filter.md).

### A drone sinks, climbs or misjudges its height as soon as the motors run

**Danger:** Fly over foam and below a net until the height is right.

1. **Vibration goes beyond the range of the accelerometer.** Check: Hover for ten seconds: is the mean of the vertical axis the same as on the floor? Do: Set the range to 16 g or more.
2. **The sensor is read too seldom, so fast shaking looks like slow movement.** Check: Compare the speed of the motors with the readings a second. Do: Let the chip sample fast, switch on its own low-pass filter and take every reading.
3. **The height comes from a barometer in the wind of the propellers.** Check: Log it with the motors off and on, without flying. Do: A distance sensor that looks down.

More: [Motion sensors](../components/sensors/imu.md), [Barometers for height](../components/sensors/barometer.md).

### A drone wanders although it should hold its place

1. **The floor gives the flow sensor nothing to see: plain, glossy or dark.** Check: Lay a patterned cloth under it. Read its quality number. Do: A mat with a pattern, and more light.
2. **It is too low, or tilts too fast for the sensor.** Check: Does it get better at 50 cm? Do: Switch the hold on from about 30 cm, and limit the tilt.
3. **The scale of the sensor was never measured.** Check: Carry it 2 m along a tape measure and compare. Do: Put the factor into the settings.

More: [Optical flow sensors](../components/sensors/optical-flow.md), [Choose an indoor positioning system](choose-an-indoor-positioning-system.md).

### The talking robot answers its own voice, or stops in the middle of a sentence

1. **The loudspeaker hangs on the computer, so the microphone array has no copy of the sound.** Check: Which sound card plays the voice? It must be the array. Do: Play through the array and put the loudspeaker on its plug or jack.
2. **The canceller has not found its echo, for example with a 48 kHz firmware and its old delay.** Check: Play ten seconds of noise, then `python xvf_host.py AEC_AECCONVERGED`: it must say 1. Do: Take the 16 kHz firmware, or set AUDIO_MGR_SYS_DELAY to -32 and save.
3. **The loudspeaker is too loud, rattles, or shakes the microphones through the body.** Check: Halve the volume. Better? Do: A loudspeaker in a closed box, on rubber, far from the microphones.
4. **There is no canceller at all, as with a plain USB microphone or an old HAT.** Check: Look in the data of the microphone for echo cancellation. Do: Switch the microphone off while the robot speaks, or take an array that has one.

More: [Choose ears for a robot](choose-ears-for-a-robot.md), [Microphones, loudspeakers and amplifiers](../components/displays-audio/microphone-speaker.md).

### The microphone chip answers on I2C, but the recording is silent

1. **It was set up before the processor gave it the clocks, so it never locked.** Check: Set it up again two seconds after I2S has started. Is there sound now? Do: Start I2S first, then set up the chip.
2. **Master clock and sample rate do not belong together.** Check: At 16 kHz the ES7210 wants 4.096 MHz. Is that what the program sets? Do: Take a pair from the chip's table, best 256 times the sample rate.
3. **The microphones are on the other data line: the ES7210 has one for each pair.** Check: Which microphones does the circuit put on the line that you read? Do: Read the other line, or let the chip send all four on one line (TDM).

More: [Microphones, loudspeakers and amplifiers](../components/displays-audio/microphone-speaker.md), [ESP-SR](../software/firmware/esp-sr.md).

## ROS 2

### The topic is there, but nothing arrives

1. **Sender and receiver ask for different quality of delivery.** Check: `ros2 topic info -v /name`: compare Reliability and Durability. Do: The receiver on best effort, or both the same.
2. **The names differ by a slash or a namespace.** Check: `ros2 node info` on both nodes. Do: The same full name, by a remap.
3. **Nobody sends: the node waits for its start, or for somebody who listens.** Check: `ros2 topic hz`, and `ros2 lifecycle get` for the node. Do: Activate the node.
4. **In Docker the list works but no data comes.** Check: Does it run with `--ipc host`? Do: Add `ipc: host`, or send by UDP only.

More: [skill ros2-core](../../skills/ros2-core/SKILL.md), [skill perception-lidar](../../skills/perception-lidar/SKILL.md), [skill ops-docker-ci](../../skills/ops-docker-ci/SKILL.md).

### My laptop does not see the robot's topics

1. **Different domain number or middleware.** Check: `printenv | grep -E 'ROS|RMW'` on both. Do: The same ROS_DOMAIN_ID and RMW_IMPLEMENTATION.
2. **The command line remembers an old state.** Check: `ros2 daemon stop`, then ask again. Do: Do so after each change.
3. **The network does not pass on the search messages: guest Wi-Fi, VPN, firewall.** Check: Does `ping` work while topics do not? Do: Name the other computer in ROS_STATIC_PEERS, or use Zenoh.
4. **The robot's programs started before the network was up.** Check: Restart them now: do they appear? Do: Let the service wait for the network.

More: [skill ros2-core](../../skills/ros2-core/SKILL.md), [skill ops-fleet](../../skills/ops-fleet/SKILL.md), [skill ops-bringup](../../skills/ops-bringup/SKILL.md), [Choose a ROS 2 middleware](choose-a-ros2-middleware.md).

### RViz says "No transform" or shows the robot in pieces

1. **Nobody tells the angles of the wheels or joints.** Check: `ros2 topic echo --once /joint_states`. Do: Start the joint state broadcaster, or its publisher with a window.
2. **The name of a frame differs between driver and model.** Check: `ros2 run tf2_tools view_frames` draws the tree. Do: One name.
3. **The clocks differ: two computers, or simulated and real time mixed.** Check: Does the message speak of the future or the past? Do: chrony on all computers; `use_sim_time` on all nodes or none.

More: [skill ros2-robot-description](../../skills/ros2-robot-description/SKILL.md), [skill ros2-core](../../skills/ros2-core/SKILL.md), [skill ops-bringup](../../skills/ops-bringup/SKILL.md).

### The robot jumps between two places in RViz

1. **Two programs send the same transform, such as the wheels' controller and the filter.** Check: `ros2 topic info -v /tf`: who sends? Do: One owner for each edge; switch it off in the other.
2. **The IMU's or camera's driver sends its place as well.** Check: Look for `publish_tf` among its settings. Do: Set it to false, or take the frame out of the model.

More: [skill perception-slam](../../skills/perception-slam/SKILL.md), [skill arch-robot-architecture](../../skills/arch-robot-architecture/SKILL.md), [skill perception-camera](../../skills/perception-camera/SKILL.md).

### A node freezes after it calls a service

1. **It waits for the answer inside its own callback, so nobody can receive the answer.** Check: Look for a waiting call in a callback. Do: Call without waiting, or a callback group of its own and several threads.
2. **All callbacks are in one group, so they still run one by one.** Check: Is a MultiThreadedExecutor there, but no group? Do: A group for the slow one.

More: [skill ros2-core](../../skills/ros2-core/SKILL.md), [skill arch-robot-architecture](../../skills/arch-robot-architecture/SKILL.md).

### I changed the code or a setting, and nothing changes

1. **The installed copy runs, not your file.** Check: Was it built with `--symlink-install`? Do: Build again, then `source install/setup.bash`.
2. **The name in the YAML file is not the node's full name.** Check: `ros2 param get` shows the value that it really has. Do: The full name, or `/**/name:`.
3. **An old copy of the program still runs.** Check: `ros2 node list` shows it twice. Do: Stop the old one.

More: [skill ros2-core](../../skills/ros2-core/SKILL.md), [skill arch-robot-architecture](../../skills/arch-robot-architecture/SKILL.md), [skill manip-moveit2](../../skills/manip-moveit2/SKILL.md).

### The controller manager waits for ever, or a controller does not start

1. **The control node died before.** Check: Read its log from the top and mend the first error. Do: Mostly the robot model, or a joint that is not in it.
2. **The plugin's name differs in one of three places.** Check: Compare the XML, the URDF and the build file. Do: The same name, build again, source again.
3. **The settings went only to the control node.** Check: Does the spawner have `--param-file`? Do: Give them to the spawner.

More: [skill ros2-control](../../skills/ros2-control/SKILL.md).

### The base ignores /cmd_vel

1. **It wants TwistStamped and gets Twist, or the other way round.** Check: `ros2 topic info -v /cmd_vel` shows two types. Do: `-p stamped:=true` for the keyboard program, or a node between.
2. **The controller listens on another name.** Check: `ros2 topic list | grep cmd_vel`. Do: Remap it.
3. **The emergency stop, a lock or the collision guard holds it.** Check: Is the button out? Does the collision monitor lack a sensor? Do: Release it, or give the guard its sensor back.

More: [skill ros2-control](../../skills/ros2-control/SKILL.md), [skill nav-nav2](../../skills/nav-nav2/SKILL.md), [skill arch-safety](../../skills/arch-safety/SKILL.md).

### It works in my terminal but not as a service at start-up

1. **The service does not read your .bashrc.** Check: `journalctl -u` says "command not found". Do: Source the ROS files in the start line of the service.
2. **Network or USB are not ready yet.** Check: Start it by hand after the boot: does it run? Do: Let it wait for the network, and use lasting device names.
3. **A node died but the service still counts as running.** Check: Is each node in `ros2 node list`? Do: `respawn=True`, or end all when one ends.

More: [skill ops-bringup](../../skills/ops-bringup/SKILL.md).

## Maps and driving

### The robot drifts away from its place on the map

1. **The wheels tell wrong distances.** Check: Drive 3 m and turn ten times on the spot, then compare with the tape. Do: Correct the wheel's size, then the width between the wheels.
2. **The wheels slip, or it turns on four fixed wheels.** Check: Does the error come with turning? Do: Add a gyro for the heading.
3. **The lidar's place or angle in the model is wrong.** Check: Do walls bend or double while it turns? Do: Measure the mount, mend the joint.
4. **The first place on the map was wrong.** Check: Set it again by hand in RViz. Do: Give a start pose.

More: [Wheels and odometry](../concepts/wheels-and-odometry.md), [skill perception-slam](../../skills/perception-slam/SKILL.md), [skill ros2-control](../../skills/ros2-control/SKILL.md), [skill nav-nav2](../../skills/nav-nav2/SKILL.md).

### The map has double or bent walls

1. **Bad distances from the wheels.** Check: Drive a square and see where it thinks it ended. Do: Calibrate the wheels.
2. **The lidar is turned or tilted against the model.** Check: Turn on the spot: does the scan smear? Do: Mend the angle, and use the robot's own clock for the stamps.
3. **It was driven too fast.** Check: Make the map again at walking pace. Do: Slow turns, and end where you began.

More: [skill perception-slam](../../skills/perception-slam/SKILL.md), [skill perception-lidar](../../skills/perception-lidar/SKILL.md).

### Nav2 does not start, or stops after a minute

1. **Nobody has said where the robot is.** Check: Is there a frame from map to odom? Do: Set the first pose in RViz within a minute, or `set_initial_pose: true`.
2. **The map is not loaded.** Check: `ros2 lifecycle get /map_server`. Do: The full path to the map file.
3. **A part of the settings file was cut away.** Check: Read the first error; often it is the docking server. Do: Keep the section, or take the node out.

More: [skill nav-nav2](../../skills/nav-nav2/SKILL.md).

### The robot sees obstacles that are not there

1. **Old obstacles are never taken away.** Check: Clear the costmap: is it free now? Do: `clearing: true`, and a ray that reaches further than the marks.
2. **The lidar sees the robot itself.** Check: Do the points move along with the robot? Do: Cut these angles out of the scan.
3. **The camera sees the floor as a wall.** Check: Does it come with bumps or a tilted camera? Do: Set the lowest height, and mend the camera's angle.

More: [skill nav-nav2](../../skills/nav-nav2/SKILL.md), [skill perception-lidar](../../skills/perception-lidar/SKILL.md).

### The robot brushes corners or drives into things

**Danger:** No lidar or camera in this wiki's lists is a safety device. Keep people away while you test.

1. **The thing is above or below the lidar's plane, such as a table top.** Check: Kneel down and look along the lidar. Do: A depth camera for what lies outside the plane.
2. **The shape of the robot in the settings is too small.** Check: Show the footprint in RViz and compare, arms too. Do: The real shape, and a wider soft border.
3. **Glass or black things do not reflect.** Check: Look at the scan in front of it. Do: Mark them on the map as closed.

More: [skill nav-nav2](../../skills/nav-nav2/SKILL.md), [Choose a lidar and a depth camera](choose-a-lidar-and-a-depth-camera.md), [2D lidars of other makers](../components/sensors/2d-lidar.md).

### The robot swings left and right on its way, or creeps at the goal

1. **It looks too short a way ahead for its speed.** Check: Half the speed: is it quiet? Do: A longer look-ahead that grows with the speed.
2. **The goal asks for an angle finer than the robot can hold.** Check: Does it turn to and fro only at the end? Do: A wider `yaw_goal_tolerance`.
3. **The computer does not keep up.** Check: Look for warnings about the missed rate. Do: For MPPI a smaller `batch_size` first.

More: [skill nav-planning](../../skills/nav-planning/SKILL.md).

## Learned policies

### The trained policy moves strangely or does nonsense

**Danger:** First run slowly, with a hand at the switch and nobody in reach.

1. **The cameras have other names, another order or another place than at the recording.** Check: Put a recorded picture beside a live one. Do: The same settings as at the recording; put the camera back.
2. **The joints are calibrated differently.** Check: Play a recorded episode back: does the arm do the same? Do: The same `--robot.id` as at the recording.
3. **Light, table or thing differ from what it has seen.** Check: Rebuild the scene of the recording. Do: Record more, with more variety, where it fails.

More: [skill learn-robot-learning](../../skills/learn-robot-learning/SKILL.md), [Choose a robot learning policy](choose-a-robot-learning-policy.md).

### The network is right on the PC and gives nonsense on the Jetson, without an error

1. **The pictures are prepared differently: size, order of the colours, scale of the values.** Check: Give both the same saved input, not the camera. Do: The same preparation as in the training.
2. **FP16 is too coarse for a layer.** Check: Compile once without `--fp16` and compare both with ONNX Runtime: `polygraphy run model.onnx --trt --onnxrt`. Do: Keep that layer, or the whole network, in FP32.
3. **A fault in TensorRT 10.3 of JetPack 6.2, confirmed by NVIDIA for VGGT on Orin.** Check: Is it wrong in FP32 too, and right in ONNX Runtime? Do: TensorRT 10.16: it comes with JetPack 7.2, or beside the old one on 6.2.2.

More: [3D from several pictures](../robot-learning/models/3d-from-pictures.md), [TensorRT](../robot-learning/frameworks/tensorrt.md), [skill learn-edge-deployment](../../skills/learn-edge-deployment/SKILL.md).

### The training looks good, but the robot fails

1. **It has learned the way by heart.** Check: Move the thing by a hand's width. Do: Demonstrations from more places, and mistakes that are put right.
2. **The loss does not measure success.** Check: Try several saved states on the robot, each many times. Do: Choose by success on the robot.

More: [skill learn-robot-learning](../../skills/learn-robot-learning/SKILL.md).

### The arm stops for a moment again and again while the policy runs

1. **The arm waits for the next answer of a slow model.** Check: Time one answer and compare it with the length of a chunk. Do: Compute ahead while it moves (`--inference.type=rtc`), or a computer with a faster card.
2. **The computer throttles in the heat.** Check: Is it well for the first minutes only? Do: A fan, or a lower but steady clock.

More: [skill learn-robot-learning](../../skills/learn-robot-learning/SKILL.md), [skill learn-edge-deployment](../../skills/learn-edge-deployment/SKILL.md), [Delay from the policy to the motor](../concepts/delay-from-policy-to-motor.md).

### It works in simulation but not on the robot

**Danger:** Hang a walking robot on a rope for its first steps.

1. **Order or sign of the joints, or the order of the quaternion, differ.** Check: Move each joint alone by name and compare. Do: Map them by name. MuJoCo writes w first, ROS writes w last.
2. **The real motors are slower and weaker, and the answers come later.** Check: Give both the same step and lay the curves over each other. Do: Model delay, motor curve and voltage, then train again.
3. **Floor and masses differ.** Check: Weigh the robot; tilt a plate until it slides. Do: Set the values, and train with a range around them.

More: [skill sim-to-real](../../skills/sim-to-real/SKILL.md), [Frames, units and rotations](../concepts/frames-units-and-rotations.md), [Sim-to-Real](../papers/sim-to-real.md).

### Training or the model stops with "out of memory"

1. **The batch or the number of simulated robots is too large.** Check: Halve it. Do: Go down until it runs.
2. **The model is too large for the card.** Check: Compare with the memory on the model's page. Do: A smaller model, or a rented card.
3. **On a Jetson everything shares one memory.** Check: `tegrastats` with all programs running. Do: FP16, a smaller model, fewer programs.

More: [Train a robot to walk or balance](train-a-robot-to-walk-or-balance.md), [Choose a robot learning policy](choose-a-robot-learning-policy.md), [skill learn-edge-deployment](../../skills/learn-edge-deployment/SKILL.md).

## Simulation and models

### The robot explodes, shakes or flies away in simulation

1. **Two parts overlap at the start.** Check: Show the collision shapes; lift the robot a little. Do: Simpler shapes, start just above the ground, no contact between neighbours.
2. **Mass or inertia in the wrong unit, or impossible.** Check: Compare the total mass with the scale; look for inertias of 0 or 1. Do: Take them from the CAD, in kg and kg·m².
3. **Gains or end stops are too hard for the time step.** Check: Halve the time step: is it quiet? Do: Lower gains, softer stops, or keep the smaller step.

More: [skill ros2-robot-description](../../skills/ros2-robot-description/SKILL.md), [skill sim-mujoco](../../skills/sim-mujoco/SKILL.md), [skill sim-gazebo](../../skills/sim-gazebo/SKILL.md), [Get from CAD to a robot model](get-from-cad-to-a-robot-model.md).

### The robot falls through the floor in simulation

1. **The parts have only a look and no collision shape.** Check: Show the collision shapes in the viewer. Do: Add a box, cylinder or sphere to each part that touches.
2. **In Gazebo one plugin in the world file replaced the usual ones.** Check: Does the world name a plugin, but not Physics? Do: List Physics, UserCommands and SceneBroadcaster as well.
3. **The mesh is 1000 times too small.** Check: Look at its size in the viewer. Do: `scale="0.001 0.001 0.001"` for millimetres, none for metres.

More: [skill sim-gazebo](../../skills/sim-gazebo/SKILL.md), [skill sim-mujoco](../../skills/sim-mujoco/SKILL.md), [skill ros2-robot-description](../../skills/ros2-robot-description/SKILL.md).

### The robot is invisible, huge or tiny in the viewer

1. **The path to the meshes does not fit.** Check: Read the first error: which path does it look for? Do: Install the folder of meshes and source again; in Gazebo set GZ_SIM_RESOURCE_PATH.
2. **Millimetres are read as metres.** Check: Zoom far out: is it 1000 times too large? Do: Set the scale, or export in metres.

More: [skill ros2-robot-description](../../skills/ros2-robot-description/SKILL.md), [skill sim-mujoco](../../skills/sim-mujoco/SKILL.md).

### The simulated robot does not move

1. **The simulation is paused.** Check: Does the time count? `ros2 topic echo --once /clock`. Do: Press play, or start with `-r`.
2. **The clock does not reach ROS.** Check: Is /clock empty while Gazebo runs? Do: Bridge /clock, and `use_sim_time` on all nodes.
3. **The controllers did not start.** Check: `ros2 control list_controllers`. Do: Read the first error above it.

More: [skill sim-gazebo](../../skills/sim-gazebo/SKILL.md), [skill ros2-control](../../skills/ros2-control/SKILL.md).

### The parked robot creeps, or slips on the simulated floor

1. **MuJoCo's soft friction creeps.** Check: Does it creep evenly, without wheels turning? Do: `noslip_iterations = 20`.
2. **The wheel is a mesh or a cylinder and scrubs.** Check: Try a sphere for a caster. Do: Keep the simple shape.
3. **In Gazebo the speed jumps at once.** Check: Lower the acceleration: does it grip? Do: A limit for the acceleration in the controller.

More: [skill sim-mujoco](../../skills/sim-mujoco/SKILL.md), [skill sim-gazebo](../../skills/sim-gazebo/SKILL.md).

### The simulation runs much slower than real time

1. **Contacts are computed on full CAD meshes.** Check: Count the triangles of the collision shapes. Do: Boxes, cylinders and spheres in their place.
2. **Too many lidar rays or cameras.** Check: Switch the sensors off. Do: Fewer rays, smaller pictures, lower rate.
3. **The picture is drawn by the processor.** Check: Is the graphics card idle? Do: Run without a window, or mend the graphics driver.

More: [skill sim-gazebo](../../skills/sim-gazebo/SKILL.md), [skill sim-mujoco](../../skills/sim-mujoco/SKILL.md).

## Printed parts and circuit boards

### A printed part breaks, bends or gets soft

1. **The pull goes across the layers.** Check: Look at the break: is it flat and smooth along a layer? Do: Turn the part on the bed, so that the layers run along the force.
2. **PLA in the heat of a motor or of a car in the sun.** Check: Did it bend slowly and not snap? Do: PETG or ASA there.
3. **Thread locker has made ABS or polycarbonate crack.** Check: Are there fine cracks round the screws? Do: Lock nuts or spring washers in plastic.

More: [skill cad-design-for-printing](../../skills/cad-design-for-printing/SKILL.md), [FDM printer and PLA](../lab-tools/3d-printing/fdm-printer.md), [Frames, sheets, screws and inserts](../components/mechanical/frame-fastener.md).

### Screws come loose, and the robot rattles

1. **Motors shake every screw.** Check: Power off, then go over all of them after the first hour of driving. Do: Thread locker for metal in metal, lock nuts for plastic.

More: [Frames, sheets, screws and inserts](../components/mechanical/frame-fastener.md).

### My own circuit board does not work

**Danger:** First power from a bench supply with a low current limit, never from the battery.

1. **A short or a part the wrong way round.** Check: Without power: measure each supply rail against ground, and look at pin 1 of each chip. Do: Take the part off and turn it.
2. **A chip gets no power.** Check: Measure the supply at the pins of each chip, not at the plug. Do: Bridge it with a wire, and mend the drawing.
3. **The drawing of the footprint is not the one of the chip.** Check: Lay the chip on a 1:1 print; compare the datasheet's last page. Do: The right footprint in the next version.

More: [skill pcb-freeze-gate](../../skills/pcb-freeze-gate/SKILL.md), [skill pcb-kicad-checks](../../skills/pcb-kicad-checks/SKILL.md), [skill pcb-esp32-board](../../skills/pcb-esp32-board/SKILL.md).

### Wi-Fi is good on the desk and bad in the robot

1. **Metal, carbon fibre, the battery or a cable lies near the antenna.** Check: Take the board out of the case: is it good again? Do: 15 mm of free space round the antenna, or an antenna outside.
2. **The regulator cannot give the peak of the radio.** Check: Does the board restart when Wi-Fi begins? Do: A stronger regulator, and 22 µF at the module.

More: [skill pcb-esp32-board](../../skills/pcb-esp32-board/SKILL.md), [Wi-Fi, LoRa and mobile network modules](../components/communication/radio-module.md), [Frames, sheets, screws and inserts](../components/mechanical/frame-fastener.md).
<!-- index:end -->

## Where this comes from

The faults are collected from the traps of this wiki's skills and pages, which name their sources; each one links to them. A few first checks, such as another cable, are plain practice and have no source. The order of the causes is our judgement: cheap to check
first, then likely. Nobody counted how often each one happens. For an AI agent, the same rows stand in [faults.yaml](faults.yaml).

## Sources

1. [The skills and pages of this wiki](https://github.com/jewel-nath/robotics-wiki), accessed 2026-12-25
