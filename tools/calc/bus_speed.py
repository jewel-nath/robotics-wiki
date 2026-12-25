"""How often a bus can ask all its motors where they are and tell them where to go: Dynamixel, Feetech or classic CAN.

  python tools/calc/bus_speed.py --bus feetech --joints 6 --bit-rate 1000 --rate 50

One round reads every joint once and writes every joint once. The page wiki/concepts/how-fast-a-bus-is.md explains the sum. Not covered: CAN FD,
EtherCAT, and the time that the computer's own program takes.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("bus", "", "dynamixel is its protocol 2.0; feetech is that of the STS and SCS servos; can has short addresses (11 bits)", choices=("dynamixel", "feetech", "can")),
    Input("joints", "", "motors on this one bus", 1, 250, whole=True),
    Input("bit_rate", "kbit/s", "1 Mbaud is 1000", 1, 12000),
    Input("rate", "Hz", "rounds a second that you want", 0.1, 20000),
    Input("read_bytes", "bytes", "that each motor reports: a position is 2 (Feetech) or 4 (Dynamixel); position, speed and torque on CAN mostly 8", 1, 200, default=8, whole=True),
    Input("write_bytes", "bytes", "that each motor gets", 1, 200, default=4, whole=True),
    Input("asked", "", "together: one message for all, or CAN messages one behind the other. one-by-one: wait for each motor's answer", default="together", choices=("together", "one-by-one")),
    Input("answer_delay", "µs", "that a motor waits before it answers; 500 is what a new Dynamixel does", 0, 100000, default=500),
    Input("usb_delay", "ms", "from the last bit to your program, each time that it waits: 1 at best, 16 with an FTDI chip as it comes", 0, 1000, default=1),
]
OUTPUTS = [
    Output("round_time", "ms", "to read and write every joint once"),
    Output("highest_rate", "Hz", "rounds a second, with nothing else on the bus"),
    Output("joint_updates", "1/s", "joints times rounds"),
    Output("use", "%", "of the time at the rate that you want. Plan with 50 or less; above 100 it cannot work"),
    Output("on_the_wire", "%", "of a round in which bits really flow. The rest is waiting, which a faster bus does not shorten"),
]


def calculate(bus, joints, bit_rate, rate, read_bytes, write_bytes, asked, answer_delay, usb_delay):
    together = asked == "together"
    if bus == "can":
        if read_bytes > 8 or write_bytes > 8:
            raise ValueError("a classic CAN message holds at most 8 bytes")
        bits = joints * (55 + 10 * read_bytes + 55 + 10 * write_bytes)  # with the most stuffing that can happen
        waits = 1 if together else joints
        answers = waits
    else:
        ask_all = 14 if bus == "dynamixel" else 8  # bytes round the list of joints
        ask_one = 14 if bus == "dynamixel" else 8
        write_one = 12 if bus == "dynamixel" else 7
        reply = 11 if bus == "dynamixel" else 6
        if together:
            sent = ask_all + joints + joints * (reply + read_bytes) + ask_all + joints * (1 + write_bytes)
            waits = 1
            answers = joints
        else:
            sent = joints * (ask_one + reply + read_bytes + write_one + write_bytes + reply)
            waits = 2 * joints
            answers = 2 * joints
        bits = 10 * sent  # a byte on a serial wire has a start and a stop bit
    flowing = bits / bit_rate
    whole = flowing + answers * answer_delay / 1000 + waits * usb_delay
    return {
        "round_time": whole,
        "highest_rate": 1000 / whole,
        "joint_updates": joints * 1000 / whole,
        "use": whole * rate / 10,
        "on_the_wire": flowing / whole * 100,
    }


if __name__ == "__main__":
    run()
