---
type: guide
name: Connect a robot or gadget to a server
summary: How a robot, sensor or gadget should reach a server and where that server should run - your own computer, a private network, an MQTT broker, Cloudflare, AWS or a rented server - with what one device costs a month, the rules for a link that survives lost Wi-Fi, pairing with a code, safe updates, and the traps of Cloudflare's Durable Objects.
tags: [esp32, iot, web, deployment]
keywords: [cloud, server, websocket, mqtt, mosquitto, emqx, aws-iot-core, cloudflare, durable-objects, workers, vps, tailscale, home-assistant, offline-first, pairing, ota, secure-boot, telemetry]
question: How should my robot or gadget reach a server, and where should that server run?
options: ["no cloud, a computer in the same network", "private network such as Tailscale", "MQTT broker", "Cloudflare Workers with Durable Objects", "AWS IoT Core", "rented server"]
recommendation: "No cloud for a robot of your own: a computer in the same network, reached from outside through a private network. For many small devices with an owner each, let the device open a WebSocket to one Cloudflare Durable Object per owner, with connections that may sleep. For streams of sensor data to several listeners, an MQTT broker. In every case the device calls out, works without the link, and sends each event again until it is confirmed."
evidence: researched
last_verified: 2026-12-24
---

# Connect a robot or gadget to a server

For builders of a device that must talk to a phone app, a dashboard or an AI service. Prices were read on 2026-12-24 and
leave out taxes. The rules below were tried in a private build in December 2026, on one PC, with a program in place of
the device. They have not run on real hardware there.

## Short answer

- **Your own robot at home or in the lab needs no cloud.** Put the server on a computer in the same network. From
  outside, reach it through a private network such as Tailscale, free for personal use [1]. For ROS 2 see
  [the web bridge](../../skills/ros2-web-bridge/SKILL.md) and [the middleware guide](choose-a-ros2-middleware.md).
- **Many small devices, one owner each** (gadgets, desk robots, sensors for customers): a WebSocket from the device to
  **one Cloudflare Durable Object for each owner**. Storage, timers and the live link sit in one place, there is no
  server to look after, and a quiet device costs almost nothing.
- **Streams of measurements, several listeners:** an MQTT broker.
- **The device always calls out.** Nothing calls in. So it works behind any home router and on a phone's hotspot,
  without a fixed address or an open port.
- **It must do its job without the link.** The cloud makes it better, not possible:
  [what happened to the others](../applications/desktop-pets.md#what-works-and-what-failed).

## What decides it

- **How often it speaks.** A device that sends ten times a day and one that sends ten times a second need different
  servers and have different bills.
- **Who must hear it.** One owner, or many listeners: a broker is made for the second.
- **Who keeps the server running.** A rented server is cheap until somebody must update, watch and back it up.
- **Where the data may lie.** Voice, faces, children and health have rules of their own in many countries. Ask before
  you store them.

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| A computer in the same network, with [Mosquitto](https://mosquitto.org/) or [Home Assistant](https://www.home-assistant.io/) | yours already | private, fast, works without internet | nothing from outside | your own robots |
| A private network to it: [Tailscale](https://tailscale.com/pricing) | free for personal use, 6 users and 50 tagged machines [1] | your robot looks as if it were in your house; no open port | runs on Linux boards, not on a small microcontroller | reaching a robot in the field |
| **Cloudflare Workers with Durable Objects** | free to 100,000 requests a day; then $5 a month and use [2] | link, storage and timers in one object for each owner; sleeps when quiet | another company's way of building; the traps below | many devices, one owner each |
| MQTT broker as a service: [EMQX Serverless](https://docs.emqx.com/en/cloud/latest/price/pricing.html) | free to 1 million connection minutes a month, about 23 devices always on; then $2 a million and $0.15 a GB [3] | made for sensors and many listeners; ESP-IDF has a client | only carries messages: storage, users and timers are yours to add | telemetry |
| [AWS IoT Core](https://aws.amazon.com/iot-core/pricing/) | $0.042 a year for a device always connected, $1 a million messages [4] | certificates for each device, rules, grows without end | much to learn; many small bills | you use AWS already |
| A rented server | from €5.49 a month without VAT at Hetzner [5] | anything runs on it, nothing ties you | updates, backups, alarms are your work | your team keeps servers anyway |

### What one device costs a month

Computed from the price lists above, beyond the free amounts, for messages of 200 bytes. For the two brokers each
message is counted in and out.

| Server | 100 messages a day | one message a second |
|---|---|---|
| Cloudflare, connections that may sleep, 10 ms of work a message | under $0.01 | $0.06 |
| Cloudflare, ordinary WebSocket | $4.15 | $4.17 |
| EMQX Serverless | $0.09 | $0.24 |
| AWS IoT Core | $0.01 | $5.19 |
| Rented server | one price for all | one price for all |

**The second row is the trap: about $4.15 a month for each device, even if it says nothing. Hibernation makes it cheap: a few
cents at most.** An object that holds an ordinary WebSocket is billed for every second it stays open. Cloudflare's own example: 100
such devices cost $419 a month [2]. With hibernation, the sleeping kind, the device stays connected and only the work is billed [6].

## Rules for a link that survives

1. **Say hello first.** The device sends its version, its hardware and what it can do. The server answers with
   everything the device needs for the day, and the time: small boards have no clock.
2. **Every event has its own random number.** The device keeps it in flash and sends it again until the server confirms
   it. The server stores each number once and confirms repeats too, because the first confirmation may have been lost.
   Then a lost connection neither loses an event nor counts it twice.
3. **Reminders and timers run on the device,** from the plan it got in the morning. The server only changes the plan.
4. **Reconnect with patience:** wait 1 second, then longer each time up to a minute, with a random part, so that a
   thousand devices do not come back at once.
5. **Refuse politely.** An unknown version gets a clear error and a closed link, not silence. Add new message kinds; do
   not change old ones.
6. **Send less.** Collect readings and send them once a minute, unless somebody is watching.

## Pairing a device with its owner

1. The device asks the server for a pairing. It gets a short code for the screen and a long secret for itself.
2. The owner types the code in the app. Codes live ten minutes and work once.
3. The device asks with its secret whether somebody has claimed it, and then receives its key. The key is sent once. The
   server keeps only a hash of it.
4. Pairing again gives a new key and kills the old one. "Remove device" does the same and closes the link.

Limit how often codes may be tried: six digits are a million guesses, which a program makes quickly.

## Updates over the air

- **Two places for firmware.** The new one goes into the unused place. ESP-IDF
  [returns to the old one](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html)
  if the new one does not report itself healthy after the start [7]. Switch that on before the first device leaves you.
- **Signed firmware.** Espressif strongly recommends Secure Boot on every device in production, and flash encryption to
  protect what is stored, keys included [8]. Both burn fuses that cannot be undone: try them on a board you can lose.
- **Check the server's certificate.** ESP-IDF brings a bundle of the usual root certificates.
- **For anything that moves,** update only when it stands still and its motors are off.

## If you take Cloudflare: traps

| Trap | Do |
|---|---|
| An ordinary WebSocket keeps the object awake, and so do `setTimeout` and `setInterval` [9] | the hibernation calls (`ctx.acceptWebSocket`), alarms instead of timers |
| Everything in memory is gone after a sleep | keep it in the object's SQLite storage |
| **An object stays in the region where it was first called,** for ever [10] | let the owner's own device or phone make the first call, or give a location hint |
| Storage can be tied to the EU or the USA, to no other country [10] | if a law wants the data in your country, plan another store for it |
| Moving objects to a Worker with another name is a migration of its own [11] | choose the Worker's name before the first release |
| A database without an ID in the settings is created at the first release [12] | commit the ID that Wrangler writes back, then run the migrations with `--remote`. Seen in a private build with Wrangler 4.171 |
| Cloudflare's Agents SDK greets each connection with messages of its own | a small device cannot read them: [switch them off](https://developers.cloudflare.com/agents/agent-class/protocol-messages/), and make the device [read-only](https://developers.cloudflare.com/agents/agent-class/readonly-connections/) |
| `@cloudflare/vitest-pool-workers` gets no more updates [13] | `@cloudflare/vitest-plugin` |
| npm 10.9.0 stopped with "Cannot read properties of null (reading 'edgesOut')" in a repository with workspaces (private build) | npm 11. It runs no install scripts until you [approve them](https://docs.npmjs.com/cli/v11/commands/npm-install-scripts) |

## When the answer changes

- **It sends pictures, sound or a map all day:** keep that inside the house, and send only results.
- **Somebody steers the robot from far away:** the delay decides, not the price. The robot must stop by itself when the
  link is lost: [the stop chain](../../skills/arch-safety/SKILL.md).
- **A fleet of robots with ROS 2:** [operating a fleet](../../skills/ops-fleet/SKILL.md).
- **It talks:** [Choose the firmware for a talking device](choose-voice-firmware.md). The voice then costs far more than
  the link.

## Sources

1. [Tailscale: pricing](https://tailscale.com/pricing), accessed 2026-12-24
2. [Cloudflare: Durable Objects pricing, with examples](https://developers.cloudflare.com/durable-objects/platform/pricing/), accessed 2026-12-24
3. [EMQX Cloud: Serverless pricing](https://docs.emqx.com/en/cloud/latest/price/pricing.html), accessed 2026-12-24
4. [AWS IoT Core: pricing](https://aws.amazon.com/iot-core/pricing/), accessed 2026-12-24
5. [Hetzner Cloud](https://www.hetzner.com/cloud/), accessed 2026-12-24
6. [Cloudflare: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/), accessed 2026-12-24
7. [ESP-IDF: over the air updates, app rollback](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html), accessed 2026-12-24
8. [ESP-IDF: security overview](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/security.html), accessed 2026-12-24
9. [Cloudflare: life of a Durable Object](https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/), accessed 2026-12-24
10. [Cloudflare: data location](https://developers.cloudflare.com/durable-objects/reference/data-location/), accessed 2026-12-24
11. [Cloudflare: renaming and transferring Durable Objects](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/), accessed 2026-12-24
12. [Cloudflare: Wrangler configuration, automatic provisioning](https://developers.cloudflare.com/workers/wrangler/configuration/), accessed 2026-12-24
13. [npm: @cloudflare/vitest-pool-workers, deprecated](https://www.npmjs.com/package/@cloudflare/vitest-pool-workers), accessed 2026-12-24
