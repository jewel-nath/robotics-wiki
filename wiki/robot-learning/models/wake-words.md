---
type: tool
name: Wake words and the end of a sentence
summary: "How a robot notices its name and hears when somebody has finished: LiveKit WakeWord, openWakeWord, microWakeWord, sherpa-onnx and Porcupine compared by licence, false alarms and how you teach them a word of your own; Silero VAD for speech or no speech, and Smart Turn, which knows a pause from an end."
tags: [voice, edge-ai, raspberry-pi, jetson, esp32, ros2]
keywords: [wake-word, hotword, keyword-spotting, livekit-wakeword, openwakeword, microwakeword, porcupine, picovoice, sherpa-onnx, silero-vad, smart-turn, turn-detection, end-of-turn, endpointing, vad, voice-activity-detection, false-alarm, push-to-talk, hey-jarvis, training, bangla, edge-impulse, tinyspeech]
kind: model
area: perception
support:
license: Apache-2.0
weights_license: "LiveKit WakeWord: Apache-2.0, products allowed. The ready words of openWakeWord: CC BY-NC-SA 4.0, no product"
links: {repo: "https://github.com/livekit/livekit-wakeword", docs: "https://docs.livekit.io/agents/multimodality/audio/wakeword/", site: "https://livekit.com/blog/livekit-wakeword-2"}
version: {tested: , latest: 2.2.0, as_of: 2026-12-29}
platforms: [linux, windows, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-31
---

# Wake words and the end of a sentence

Two small jobs around every talking robot. **Before the sentence:** did somebody call it? **After the sentence:** has the person finished, or only paused? Both run all day on the processor and need no graphics chip.
Where they stand in the chain: [Give a robot a voice](../../guides/give-a-robot-a-voice.md).

## When to use it

**First ask whether you need a wake word at all.** A button is free, never wakes by mistake, and nobody wonders whether the robot listens. In a loud hall or a class it is the better choice.

| Engine | Ready words | A word of your own | In a product | State |
|---|---|---|---|---|
| **[LiveKit WakeWord](https://github.com/livekit/livekit-wakeword)** 2.2.0 | "hey jarvis", "hey livekit" | 11 minutes on a large graphics card, about an hour on a Mac with M4 Pro, in any language its voices speak; needs an account with LiveKit's cloud for the training speech, about $1.60 for a word, less than its free credit [1] | **yes,** code and models Apache-2.0 [1] | second generation since 3 November 2026 |
| [openWakeWord](https://github.com/dscripka/openWakeWord) 0.6.0 | six, such as "alexa" and "hey jarvis", English | a free notebook, under an hour [2] | code yes; **the ready words no,** they are non-commercial [2] | last release February 2024 |
| [microWakeWord](https://github.com/OHF-Voice/micro-wake-word) | several, used by Home Assistant | "still very difficult", say its makers [3] | code Apache-2.0 | for ESP32, runs on Linux too |
| [sherpa-onnx](https://k2-fsa.github.io/sherpa/onnx/kws/index.html) | none needed | **no training:** you write the words into a text file, in English or Chinese [4] | code Apache-2.0 | alive |
| [Porcupine](https://picovoice.ai/docs/faq/general/) 4.0.1 | several | typed on the maker's website | only with a contract | **a trial only.** Its maker has no plan, free or paid, for private people any more [5] |
| [ESP-SR](../../software/firmware/esp-sr.md) | many | ordered from Espressif | only on Espressif's chips | for ESP32 |
| [Edge Impulse KWS](../../software/firmware/edge-impulse-kws.md) | none | record your own clips in any language (Bangla included); compiled to C++ with EON | free Developer plan restricts commercial deployment; Enterprise for products | for ESP32 and other MCUs, no PSRAM needed |
| **TinySpeech** [9][10] | none | train from scratch in PyTorch (QAT int8); down to ~10.8K params (~21.6 kbits, 91–94.6 % on Speech Commands, paper's figures) [9] | community ports MIT [10]; no official SDK | 2020 research architecture; use ESP-SR, microWakeWord or Edge Impulse first |

- **Take LiveKit WakeWord** on a Raspberry Pi or a Jetson. In its maker's own test it heard 89 % of the calls at one false alarm in two hours; openWakeWord heard 46 % [1]. That test was made with voices from the same source as its training,
  as the maker says itself, so expect a smaller gap. We found no measurement by anybody else; it is two months old.
- **Without a cloud account:** openWakeWord with a word that you train yourself, or sherpa-onnx.
- **The recogniser already runs all the time?** Then look for the name in the text, at the start of the line, and save the extra model. [Speech Basis](https://github.com/jetsonhacks/speech-basis) does so on a Jetson [6].

## Is somebody speaking?

- **[Silero VAD](https://github.com/snakers4/silero-vad)** 6.3, MIT: says for each 30 ms whether it hears speech, in less than 1 ms on one core of a processor [7]. It is about 2 MB, and nearly every chain below uses it. Take it, there is little to choose.
- **[Smart Turn](https://github.com/pipecat-ai/smart-turn)** 3.2, BSD-2-Clause: listens to the melody of the last 8 seconds and says whether the person has finished. 8 MB, 23 languages, **Bangla and Hindi among them** [8]. It runs only when Silero hears silence.

**The silence is the largest part of the delay you can choose.** Speech Basis waits 500 ms; with 300 ms a line is ready 0.19 s sooner, and more people are cut off when they think [6]. With Smart Turn, or with a recogniser that writes full stops, you may wait
shortly after a whole sentence and longer after "put it on the...". [A study with a real robot](../../papers/people.md#general-turn-taking-models) got its answers from 2.7 down to 1.5 s in this way.

## Setup

```bash
pip install "livekit-wakeword[listener]"      # Python 3.11 or newer; on Linux first: sudo apt install portaudio19-dev
livekit-wakeword listen hey_jarvis.onnx       # the file is among the downloads of the release
```

Your own word, on a computer with an NVIDIA card or a Mac with Apple's chip [1]:

```bash
uv tool install --python 3.13 "livekit-wakeword[train]"      # the listener alone cannot train
lk cloud auth                                                # LiveKit's own command line; then export its three keys, see [1]
livekit-wakeword setup --wakeword "hey robot"
livekit-wakeword train --wakeword "hey robot" --type standard
```

**Choose a good word** (our advice): three or four syllables, no word of daily talk, and no name that sounds like one of the family. If the recogniser must write the name, test how it spells it: spoken by a synthetic voice, "Xyla" came out of Parakeet as "sila" half of the time, and "Juniper", "Nova" and "Pixel" were right almost every time [6].

## How an agent works with it

- **ROS 2:** [livekit-wakeword-ros](https://github.com/livekit/livekit-wakeword-ros) publishes each call on `/wakeword/detected`, for Jazzy and Lyrical, from a microphone or from a topic. Humble is not planned, because its Python is too old.
- **With Home Assistant:** [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant) turns a Raspberry Pi into a voice for the house, with openWakeWord or microWakeWord on board. It replaces Wyoming Satellite, which was archived in January 2026.

## Traps

- **It wakes on the television.** With the default threshold of 0.5 LiveKit's four ready models gave 0.5 to 2.5 false alarms an hour in recorded conversations [1]. Raise it, and let a light or a sound show that the robot now listens.
- **It wakes on itself.** Without [echo cancellation](../../guides/choose-ears-for-a-robot.md#its-own-voice) the robot's own voice sets it off.
- **A product with openWakeWord's "hey jarvis"** breaks its licence. A word that you train yourself does not use that file, but look at the licences of the voices and sounds you train with.
- **Old guides to Porcupine's free plan** are out of date, and it needs a key from its maker's website.
- **Models from LiveKit WakeWord 0.x do not run in 2.x,** and the first generation was built on openWakeWord. Many articles still describe that one.
- **"Stop" is a wake word too.** Let it work while the robot speaks and moves, without the language model. It is still no [emergency stop](../../guides/size-the-power-and-the-emergency-stop.md#8-the-emergency-stop).

## Alternatives

A button; a touch on the head; or the direction and distance of a face in the camera. For all microcontroller wake-word and speech choices together: [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md). [What a robot may record in a home](../../guides/what-a-robot-may-record-in-a-home.md) says what listening all day means for the people around.

## Sources

1. [LiveKit WakeWord: README, releases and NOTICE](https://github.com/livekit/livekit-wakeword), accessed 2026-12-29
2. [openWakeWord: README](https://github.com/dscripka/openWakeWord), accessed 2026-12-29
3. [microWakeWord: README](https://github.com/OHF-Voice/micro-wake-word), accessed 2026-12-29
4. [sherpa-onnx: keyword spotting](https://k2-fsa.github.io/sherpa/onnx/kws/index.html), accessed 2026-12-29
5. [Picovoice: questions about its plans](https://picovoice.ai/docs/faq/general/), accessed 2026-12-29
6. [Speech Basis: the pipeline](https://github.com/jetsonhacks/speech-basis/blob/main/docs/pipeline.md) and [setup](https://github.com/jetsonhacks/speech-basis/blob/main/docs/setup.md), accessed 2026-12-29
7. [Silero VAD: README](https://github.com/snakers4/silero-vad), accessed 2026-12-29
8. [Smart Turn: README](https://github.com/pipecat-ai/smart-turn), accessed 2026-12-29
9. [Wong and others: TinySpeech (arXiv:2008.04245)](https://arxiv.org/abs/2008.04245), accessed 2026-12-31
10. [ESP32-robot-piloting-with-TinySpeech: MIT community port](https://github.com/antonin-lfv/ESP32-robot-piloting-with-TinySpeech), accessed 2026-12-31
