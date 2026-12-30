---
type: tool
name: Piper TTS and other small voices
summary: "Text to speech on the robot's own computer. Piper is the usual voice for a Raspberry Pi, with 64 languages, Bangla among them; its engine is GPL since 2025, and many of its voices may not go into a product. With the voices that may, and Kokoro, Kitten, Phonon and Pocket TTS as alternatives. Not the arm AgileX PiPER."
tags: [voice, edge-ai, raspberry-pi, jetson, ros2, bangladesh]
keywords: [piper, piper-tts, piper1-gpl, piper-voices, piper_ros, text-to-speech, tts, speech-synthesis, espeak-ng, gpl, lessac, hifi_tts_92, bn_bd-google-medium, bangla, bengali, bangla-tts, tiny-swara, indic-tiny-tts, kokoro, kitten-tts, phonon, pocket-tts, inflect-nano, supertonic, melotts, sherpa-onnx, onnx]
kind: model
area: perception
support:
license: GPL-3.0-or-later
weights_license: "each voice has its own: about 100 are on the project's list for commercial use, the well-known lessac, ryan and amy are not"
links: {repo: "https://github.com/OHF-Voice/piper1-gpl", docs: "https://github.com/OHF-Voice/piper1-gpl/tree/main/docs", site: "https://rhasspy.github.io/piper-samples"}
version: {tested: 1.9.3, latest: 1.9.3, as_of: 2026-12-29}
platforms: [linux, windows, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-31
---

# Piper TTS and other small voices

Reads text aloud, on a processor, without the internet. Home Assistant's foundation keeps it. **It has nothing to do with the robot arm [AgileX PiPER](../../robots/agilex-piper.md),** but both have a package called `piper_ros`:
the one from [AI4ROS](https://github.com/AI4ROS/piper_ros) speaks, the one from [agilexrobotics](https://github.com/agilexrobotics/piper_ros) moves an arm.
The whole chain: [Give a robot a voice](../../guides/give-a-robot-a-voice.md).

## When to use it

- **A robot of your own, a lesson, open source:** Piper. It speaks faster than real time even on a Raspberry Pi 4: 0.35 s of work for each second of speech with four threads, 0.81 s with one [1].
- **A closed product:** first read [the two licences](#two-licences-engine-and-voice). Often another voice is the easier way, but look at its helper too: Kokoro, Kitten, Inflect-Nano, tiny-swara and sherpa-onnx use or contain espeak-ng, which is GPL like Piper. Phonon and Indic Tiny TTS do without it.
- **English only, and the voice should sound more human:** Kokoro on a Jetson or a PC, Phonon or Kitten on a processor. See [Alternatives](#alternatives).
- **Always the same twenty sentences?** Make them once on a PC, listen, and store the sound files. That is the safest voice of all, and it is also the practical offline path for Bangla or English replies on an [ESP32](../../guides/choose-speech-for-an-esp32.md).

## Two licences, engine and voice

**1. The engine is GPL-3.0-or-later since version 1.3.0** [2]
and carries espeak-ng inside, which is GPL too. The old one, `rhasspy/piper` under MIT, was archived on 6 October 2025 and gets no repairs.
Whoever gives a robot with Piper to others must offer them the source of Piper and of what is built into one program with it. Many run it as a program of its own and talk to it over HTTP. Whether that is enough for your case is a question for a lawyer.
[Choose a licence](../../guides/choose-a-licence-for-an-open-robot.md) explains the words.

**2. Each voice has the licence of its recordings, and of the voice it was made from.** The project gives no licence for the voices and takes no position on what the law says about them [3]. The trap is `en_US-lessac`:
its recordings are for research only, and many other voices were trained on top of it.

| May go into a product, by the project's own list [4] | Not on that list |
|---|---|
| English: `en_US-hifi_tts_92-medium`, `en_US-ljspeech-high`, `en_US-kristin-medium`, `en_GB-cori-high` | `en_US-lessac`, `en_US-ryan`, `en_US-amy`, `en_US-hfc_female` |
| German: `de_DE-thorsten-medium`. Spanish: `es_ES-davefx-medium`. French: `fr_FR-siwis-medium` | `de_DE-thorsten-high`, which still comes from lessac |
| **Bangla: `bn_BD-google-medium`.** Nepali: `ne_NP-chitwan-medium` | Hindi: `hi_IN-rohan-medium`, whose licence binds your customers |

- **The name does not tell.** Many voices were trained anew in late 2026 without lessac and kept their name. The file `MODEL_CARD` beside the voice says which one you have [4]. Ship it with the voice.
- CC BY asks you to name the source. CC BY-SA, as for Bangla, also asks for the same licence for what you make from the recordings; whether a voice is such a thing is an open question [4].

## Bangla

**Bangla runs on your own computer.** Three voices, none of which needs a graphics chip:

| Voice | Speakers | Size | Wrong letters, news sentences [5] | Licence |
|---|---|---|---|---|
| Piper `bn_BD-google-medium` | 16, from Bangladesh and India | 77 MB | 5.5 % | CC BY-SA 4.0, one speaker with CMU's notice |
| [Indic Tiny TTS](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali) | a woman and a man | 22.5 M parameters | 2.1 %, its maker's own test | CC BY 4.0 |
| [tiny-swara](https://huggingface.co/Xeven7/tiny-swara) | a woman and a man | 8 MB | not in that test | Apache-2.0, with espeak-ng (GPL) in front; "research and personal projects" by its maker |

"Wrong letters" says how well a recogniser understands the voice, not how pleasant it is. **Let a native speaker listen before you choose.** Take Piper 1.9.3 or newer: it repairs words with ড়, ঢ় and য় typed in two parts, so that দিয়ে is no longer read as "di" [2].

We ran the Piper voice on a PC (Core i7-13700K, Windows): 0.02 s of work for each second of speech. A small [Bangla recogniser](whisper.md#bangla) then heard eight short sentences, most of them robot orders, from three of its speakers with 22 to 29 % wrong words and 8 to 9 % wrong letters. That is a machine judging a machine: no person has listened;
some of these are only another spelling, such as কি for কী.

## Setup

```bash
pip install piper-tts                                              # 1.9.3; ready for ARM64, so for a Pi and a Jetson too
python3 -m piper_tts.download_voices bn_BD-google-medium
python3 -m piper_tts -m bn_BD-google-medium -f hello.wav -- "আমি রান্নাঘরে যাচ্ছি"
```

Load the voice once and keep the program running: loading took 0.4 s on our PC. For that the package has a small web server (`pip install piper-tts[http]`, then `python3 -m piper_tts.http_server -m <voice>`) and a Python class, `PiperVoice`.

## How an agent works with it

- **ROS 2:** [piper_ros](https://github.com/AI4ROS/piper_ros) 3.0.0 for Humble to Lyrical, from source, GPL-3.0. The action `/say` takes the text. It builds Piper 1.9.1, so [the repaired Bangla words](#bangla) are not in it yet.
- **Make text speakable first.** "3.5 kg at 10:30" must become words, and a language model's stars and lists must go. Speak sentence by sentence while the model still writes.
- **Interruption:** stop the sound at once, and tell the model which words the person really heard.
- **A voice of your own:** the project documents training. Ask the person whose voice it is, in writing.

## Traps

- **`piper_ros` starts with `en_US-lessac-low`,** a voice whose recordings forbid business use. So does [chatbot_ros](https://github.com/AI4ROS/chatbot_ros). Change `model.filename` and `model.config_filename` before anything is sold.
- **Old code says `import piper`.** The package is called `piper_tts` since 1.9.0; the old name still works with a warning, and ends with 2.0 [2].
- **Another program plays the voice?** Then the echo canceller does not know the sound: [Its own voice](../../guides/choose-ears-for-a-robot.md#its-own-voice).
- **The project looks for people who maintain it** [6]. It is lively today, with a release on 28 December 2026.

## Alternatives

| Voice | Languages | For a robot | Licence |
|---|---|---|---|
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | 8, Hindi among them | needs a graphics chip or a PC: on a Raspberry Pi 4 it takes about 3 s for a second of speech, with four threads [1]. Unchanged since 2025 | Apache-2.0; uses espeak-ng (GPL) for unknown words and some languages |
| [Kitten TTS 2](https://github.com/KittenML/KittenTTS) Nano, Pico | 8 | 9 and 4 MB for each language, for processors; we found no figure for a Pi | Nano and Pico Apache-2.0, **the large Kitten TTS 2 not**; its package brings espeak-ng (GPL) |
| [Phonon 31M](https://huggingface.co/gradium/phonon-31m-en) | English | first sound after about 0.13 s on a Jetson Thor's processor; used by [Speech Basis](https://github.com/jetsonhacks/speech-basis) | Apache-2.0. **The larger 40M models forbid business use** |
| [Inflect-Nano v2](https://huggingface.co/owensong/Inflect-Nano-v2) | English | 8 MB, first sentence in 0.21 s on a Raspberry Pi 5 [7] | Apache-2.0, but it needs espeak-ng (GPL) in the same program |
| [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) | 7 from Europe | copies a voice from a recording; needs PyTorch | code MIT, model CC BY 4.0 after you accept its terms |

**On a microcontroller (ESP32-S3 or ESP32-P4):** Piper does not fit in microcontroller RAM. For offline on-chip synthesis see [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md) — [Ito](oido.md), `esp32-p4-tts`, `vtts` and `ESP8266SAM` for English, and [ESP-TTS](../../software/firmware/esp-sr.md) for Chinese. For Bangla on an ESP32, pre-render Piper clips on a PC or stream from a computer.

**No longer a good start:** Supertonic, archived by its maker in September 2026, and MeloTTS, unchanged since December 2024. [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) runs most of these from one program, Piper's voices too.

## Sources

1. [sherpa-onnx: voices of the VITS kind](https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/vits.html) and [Kokoro](https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/kokoro.html), measured on a Raspberry Pi 4, accessed 2026-12-29
2. [Piper: change log](https://github.com/OHF-Voice/piper1-gpl/blob/main/CHANGELOG.md), accessed 2026-12-29
3. [Piper: voice licensing](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md), accessed 2026-12-29
4. [Piper: commercial use](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md), accessed 2026-12-29
5. [Indic Tiny TTS, Bengali: comparison with other open voices](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali), accessed 2026-12-29
6. [Piper: README](https://github.com/OHF-Voice/piper1-gpl), accessed 2026-12-29
7. [Google AI Edge: Reachy voice robot on a Raspberry Pi 5](https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert_lm/reachy-voice-robot), accessed 2026-12-29
