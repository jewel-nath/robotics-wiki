---
type: guide
name: Give a robot a voice
summary: "Software that lets a robot hear, think in words and speak on its own computer: three ready sets, for a Raspberry Pi 5 alone, a Jetson, and a robot with a PC beside it, with the seconds from the end of a sentence to the first sound as somebody measured them, the memory, the licences, Bangla, and why the language model never drives a motor."
tags: [voice, raspberry-pi, jetson, ros2, edge-ai, bangladesh]
keywords: [voice-assistant, speech-to-speech, talking-robot, conversation, latency, voice-to-voice, stt, tts, llm, whisper, moonshine, parakeet, piper, wake-word, barge-in, interruption, gemma-4, litert-lm, speech-basis, reachy-mini, pipecat, livekit, chatbot_ros, whisper_ros, llama_ros, piper_ros, home-assistant, wyoming, realtime-api, cloud, offline, children, bangla, bengali]
question: Which software lets my robot listen, answer and speak, and how long do people wait for the answer?
options: [whisper, piper-tts, wake-words, llama-cpp, "LiteRT-LM with Moonshine on a Raspberry Pi 5", "Speech Basis on a Jetson", "speech-to-speech on a PC", chatbot_ros, "a cloud service"]
recommendation: "Fixed orders without a language model when twenty sentences are enough. To talk freely: Google's voice robot sample on a Raspberry Pi 5 with 8 GB (about 3 s), Speech Basis on a Jetson, or Hugging Face's speech-to-speech on a PC with a graphics card beside the robot. The model may only choose among the robot's own skills, and 'stop' works without it."
evidence: researched
last_verified: 2026-12-29
---

# Give a robot a voice

For a robot with a Raspberry Pi, a Jetson or a PC beside it. For a gadget with an ESP32 alone: [Choose speech for an ESP32](choose-speech-for-an-esp32.md) (what runs offline on the chip) and [Choose the firmware for a talking device](choose-voice-firmware.md) (firmware that talks to a server or cloud). The microphones come first, because no software repairs a bad ear:
[Choose ears for a robot](choose-ears-for-a-robot.md).

## Short answer

**Do people only give orders?** "Come here", "stop", "take the red box": then leave the language model out. A recogniser and your own list of sentences answer sooner and always in the same way, and leave far more of a small computer to Nav2 and the cameras. This is our first advice for most robots.

**Shall it talk freely?** Three sets that others have put together. We have run none of them; each delay is from the makers of the set or of its parts, on the computer named:

| Set | A. Raspberry Pi 5 alone | B. Jetson | C. PC beside the robot |
|---|---|---|---|
| **Start from** | [Reachy voice robot](https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert_lm/reachy-voice-robot), a sample by Google | [Speech Basis](https://github.com/jetsonhacks/speech-basis) by JetsonHacks | [speech-to-speech](https://github.com/huggingface/speech-to-speech) 1.1.0 by Hugging Face |
| **Computer** | 8 GB | Orin Nano Super with JetPack 7.2; its maker ran it there and on a Thor, on nothing between | a card with 24 GB, or a Mac with 16 GB [3]. The robot needs only a Raspberry Pi |
| **Ears** | [ReSpeaker XVF3800](choose-ears-for-a-robot.md) on USB | ReSpeaker Flex or XVF3800 on USB | the array on the robot's Raspberry Pi |
| **Its name** | [LiveKit WakeWord](../robot-learning/models/wake-words.md) or a button; the sample has neither | in it: finds the name in the text | on the robot, so that the PC hears nothing before |
| **Speech to text** | Moonshine Tiny | Parakeet TDT 0.6B v2 | Parakeet TDT 0.6B v3 |
| **Language model** | Gemma 4 E2B in LiteRT-LM | Gemma 4 E2B with 8 GB, Nemotron 3.5 Bolt E4B with 16 GB and more | Qwen3.5 4B, or any that llama.cpp serves |
| **Voice** | Inflect-Nano v2 | Phonon 31M | Qwen3-TTS |
| **From the last word to the first sound** | **2.7 to 3.1 s,** measured by its makers after warming up; the first turn about twice as long [1] | **0.7 s** with Gemma, 0.9 s with Nemotron, on an AGX Thor, waiting only 0.3 s for the end of the sentence. On the Orin Nano it runs, and nobody has published its delay [2] | not published; it writes each stage into its log. Another set, NVIDIA's Nemotron models in Pipecat with a language model of 30 B: **0.5 s on an RTX 5090, 1.2 s on a DGX Spark** (the middle value), and about 0.25 s more until it is heard [4] |
| **Memory** | 2.4 GB [1] | about 5 GB with Gemma: 2 for speech, 3 for the model; about 7 GB with Nemotron (added from [2], measured on the Thor, not on an Orin Nano) | 24 GB on the card, less with a smaller model |
| **Languages** | English | English | hears 25 from Europe; look whether the voice has yours |
| **Interrupt it** | no: it does not listen while it speaks [1], so not even "stop" gets through | yes | yes, `--echo-cancellation` |
| **In a product** | **not as it comes.** The models for speech and talk are Apache-2.0 and MIT, but the voice needs espeak-ng, which is GPL-3.0 and runs inside the same program, and the detector for things is YOLO26 under AGPL [1]. Both must be replaced in the code | yes, with credit to NVIDIA [2] | look at each model that you choose |

- **Set A knows two bodies: a Mac and a Reachy Mini.** For your robot you write its microphone, loudspeaker, camera and gestures yourself, as four small Python classes [1]. Sets B and C take any sound card.
- **In set C** a small client on the robot sends the sound to the PC and plays the answer. On the PC: `speech-to-speech serve --host 0.0.0.0`, because without `--host` it hears only its own computer. On the robot: `speech-to-speech talk --url ws://<PC>:8765/v1/realtime`, or any program for OpenAI's realtime interface [3].
- **ROS 2 is a must?** [chatbot_ros](https://github.com/AI4ROS/chatbot_ros) 2.3.0 (Apache-2.0; the parts that hear and speak are GPL) joins speech, llama.cpp, Piper and echo cancelling for Humble, Jazzy and Lyrical, and can be interrupted. It is built from source; we found no measured delay.
- **Only a voice for announcements?** [Piper](../robot-learning/models/piper-tts.md) alone: `/say` in [piper_ros](https://github.com/AI4ROS/piper_ros).
- **An older Orin Nano set for comparison:** Whisper tiny, a model of 1.5 B in Ollama and Kokoro took 2.6 to 3.5 s [5].

## What decides it

1. **The delay.** In a study with a robot, people got their answer after 1.5 s in place of 2.7 s and [liked that better](../papers/people.md#general-turn-taking-models). Until it speaks, let the robot nod, blink or say "hm" at once.
2. **The language.** The three sets speak English well. For other languages you choose the parts yourself: [below](#bangla-and-other-languages).
3. **The memory** that maps, cameras and policies leave free. On a Raspberry Pi with 8 GB, set A leaves about 5 GB, but the language model keeps the processor busy while it thinks, and ROS 2 needs that too. An [AI HAT+ 2](../components/computers/ai-accelerator.md) takes the model off the processor, not faster but beside it; set A does not know it. On a Jetson with 8 GB, set B leaves about 3 GB for the system, the cameras and [a policy](choose-a-robot-computer.md#how-fast-a-learned-policy-runs) (computed).
4. **What must work without the network.** With a PC beside the robot at least the name, "stop" and "I cannot reach my computer" belong on the robot.
5. **The licence,** if you sell it: the trap is nearly always the voice or the wake word, not the model.

## Where the seconds go

| Part | Raspberry Pi 5 [1] | AGX Thor [2] | RTX 5090, the Nemotron set [4] |
|---|---|---|---|
| Waiting to be sure that the person has finished | in the 2.7 to 3.1 s | 0.3 to 0.5 s, you choose | 0.2 s |
| Speech to text | 0.39 s | 0.1 s | 0.02 s |
| The model until the first sentence, or its first word (5090) | **1.85 s** | the rest | 0.17 s |
| The first sound of the voice | 0.21 s | 0.13 s | 0.11 s |

What helps, in this order: a **short prompt** that starts the same way each time; speaking the **first sentence** while the model writes the second; models that **stay loaded**; thinking switched off; and a [detector for the end of a sentence](../robot-learning/models/wake-words.md#is-somebody-speaking)
instead of a long silence. A tool costs a second round: on the Thor an answer with a quick tool came after 1.2 s in place of 0.7 s, so say "Let me look" first [2].

## From words to movement

```
ears -> name heard? -> text -> "stop"? -> language model -> one of your skills -> your check -> ROS 2 action
                                 |                                                    |
                                 +-> stops at once, without the model                 +-> no: it says why
```

- **The model chooses, it does not drive.** It may call `go_to("kitchen")`. Speed, distance and force belong to [Nav2](../software/navigation/nav2.md), the arm's planner and the motor's firmware. [Why](../papers/language.md#what-must-never-be-left-to-a-language-model).
- **A small model errs often:** about one line in five with the one that fits into 8 GB. [The figures](../robot-learning/frameworks/llama-cpp.md#from-words-to-actions). So the robot repeats an order as a question before it grips or drives far.
- **"Stop" by voice is a comfort, not a safety device.** It fails in noise. The [red button](size-the-power-and-the-emergency-stop.md#8-the-emergency-stop) stays.

## Interruption and echo

People talk over a robot that explains too long. It must then fall silent at once, and remember only what was really heard. For that it must not hear itself:

- **With an array that cancels the echo,** play the voice through the array, and leave the canceller in the software off. Two in a row may take away the person too; this is our advice, so test both ways.
- **Without one,** the program that plays the voice must also cancel. In [one project's measurements, with a robot's loudspeaker and the microphone of a laptop](https://github.com/oscar-lima/realtime_api#measured-on-real-hardware) WebRTC took out 26 to 47 dB, and most of the speech as loud as the echo still got through; of speech 12 dB quieter more than half was lost.
- **Neither works?** Close the microphone while the robot speaks, and keep its sentences short.

[Its own voice](choose-ears-for-a-robot.md#its-own-voice) has the test that shows whether the canceller has found its echo.

## Bangla and other languages

**A robot can hear and speak Bangla without a cloud.** No finished set does it, so you join the parts, for example in ROS 2 with chatbot_ros, whose recogniser and voice both have Bangla files. Its [`piper_ros`](../robot-learning/models/piper-tts.md#how-an-agent-works-with-it) still builds Piper 1.9.1, which misreads some Bangla words:

| Part | Take | Care |
|---|---|---|
| Speech to text | TinyASR `bn`, or Vosk's small `bn` model for a product | [14 to 21 % wrong words](../robot-learning/models/whisper.md#bangla) in clean test speech. **Not Whisper:** three words of four are wrong or worse |
| End of the sentence | Smart Turn knows Bangla | |
| Language model | try the newest small ones yourself | we found no measurement of a small model that chooses tools from Bangla orders. For fixed orders you need none |
| Voice | [three voices](../robot-learning/models/piper-tts.md#bangla), Piper's first | let a native speaker judge them |

**European languages:** set C, once you have checked its voice. **Others, such as Hindi, Arabic or Turkish:** TinyASR hears 75 languages, and Piper speaks 64. **On a screen** Bangla and Hindi letters need [a trick of their own](choose-voice-firmware.md#bangla-hindi-and-arabic-on-the-screen).

## Cloud or on board

**A cloud service** knows more languages and accents, thinks better, and needs no computer. It costs money for each minute ([figures for an hour of talk](../applications/desktop-pets.md#project-ideas)), stops with the network, and sends what is said in the room to a company.
It is not always quicker: one robot answered about 2 s after the person had stopped, with OpenAI's realtime service [6]. **On board** costs nothing for each minute and keeps the voices in the house, with a simpler mind.
**The middle way** is often best: the name, "stop" and the fixed orders on the robot, the free talk on a PC or in a cloud, and a sentence of its own for the moment when nothing answers.
Programs that join such services: [Pipecat](https://github.com/pipecat-ai/pipecat) (BSD-2-Clause) and [LiveKit Agents](https://github.com/livekit/agents) (Apache-2.0). Both can use models on your own computer too.

## Children, guests and recording

- **A light shows when it listens,** and a switch turns the ears off.
- **Store no sound and no text** unless you look for a fault, and delete it on a fixed day. [What a robot may record in a home](what-a-robot-may-record-in-a-home.md).
- **Children:** a small model says wrong and unfit things with full confidence, and [the filters of AI toys have failed](../applications/desktop-pets.md#gaps). Use fixed orders and sentences that you wrote yourself, or stay beside them. Ask the parents before a service in the cloud hears their children.
- **Everybody in the room can give orders.** A voice is no key: nothing that opens a door, spends money or moves near a person should follow from speech alone.

## Traps

- **Two Pipers:** Piper the voice is not [PiPER the arm](../robots/agilex-piper.md), and each has a `piper_ros`.
- **The default voice of `piper_ros` and `chatbot_ros` may not go into a product.** [Which ones may](../robot-learning/models/piper-tts.md#two-licences-engine-and-voice).
- **Old recipes:** Porcupine's free plan, Wyoming Satellite, the MIT version of Piper, Supertonic, and NVIDIA Riva on an Orin with JetPack 7.2 are gone or lead nowhere. The pages above say what replaced them.
- **An open door in your network:** the servers of all three sets ask for no password [1][2][3]. Keep them on the robot itself or behind a firewall.
- **It worked on the desk.** Test with the motors on, at two metres, with a second person talking.
- **Young programs:** sets A and B are from 2026, and all three change each month. Write down the exact versions that worked.

## When the answer changes

- **The robot must also see and grip with a large policy:** put the talk on a second computer or on a PC.
- **It lives in a house with Home Assistant:** let that do the work, with [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant) as the robot's ears, and offer the robot's skills to it.
- **A loud fair:** a button and a microphone in the hand, and fixed orders.
- **It has 16 GB on a Raspberry Pi:** the memory allows a larger model, but the Pi is no faster. The answer comes later, not better.

## Sources

1. [Google AI Edge: Reachy voice robot, README with its measurements](https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert_lm/reachy-voice-robot), accessed 2026-12-29
2. [Speech Basis: README](https://github.com/jetsonhacks/speech-basis), [pipeline](https://github.com/jetsonhacks/speech-basis/blob/main/docs/pipeline.md), [models](https://github.com/jetsonhacks/speech-basis/blob/main/docs/models.md) and [assistant](https://github.com/jetsonhacks/speech-basis/blob/main/demos/assistant/README.md), accessed 2026-12-29
3. [Hugging Face: speech-to-speech, README](https://github.com/huggingface/speech-to-speech), accessed 2026-12-29
4. [Daily: voice agents with NVIDIA's open models, measured on an RTX 5090 and a DGX Spark, January 2026](https://www.daily.co/blog/building-voice-agents-with-nvidia-open-models/), accessed 2026-12-29
5. [Max M. Lang: on-device voice assistant on an Orin Nano](https://maxmlang.github.io/jetson-voice-assistant/), accessed 2026-12-29
6. [realtime_api for ROS: README](https://github.com/oscar-lima/realtime_api), accessed 2026-12-29
