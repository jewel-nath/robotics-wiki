---
type: tool
name: Whisper and smaller speech recognisers
summary: "Speech to text on the robot's own computer: when OpenAI's Whisper is still right, and which small model beats it on a Raspberry Pi 5 or a Jetson - Moonshine, Parakeet, TinyASR, Vosk - with error rates, seconds, memory, licences, and why Whisper cannot write Bangla."
tags: [voice, edge-ai, raspberry-pi, jetson, ros2, python]
keywords: [whisper, speech-to-text, stt, asr, speech-recognition, whisper.cpp, faster-whisper, whisper-large-v3-turbo, distil-whisper, whisper-trt, moonshine, parakeet, nemotron, nemo-speech.cpp, riva, canary, tinyasr, thoratsr7, vosk, sherpa-onnx, whisper_ros, tinyasr_ros, streaming, word-error-rate, bangla, bengali, offline]
kind: model
area: perception
support:
license: MIT
weights_license: "MIT for Whisper; the small ones differ: Moonshine MIT, Parakeet CC BY 4.0, Vosk mostly Apache-2.0, TinyASR Apache-2.0"
links: {repo: "https://github.com/openai/whisper", docs: "https://github.com/ggml-org/whisper.cpp", site: "https://openai.com/index/whisper/"}
version: {tested: , latest: "20250625", as_of: 2026-12-29}
platforms: [linux, windows, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-31
---

# Whisper and smaller speech recognisers

Turns what somebody says into text, without the internet. Whisper is OpenAI's open model from 2022 and still the best known. For a robot that must answer at once, smaller and newer models are now the better start.
The whole chain, from ear to voice: [Give a robot a voice](../../guides/give-a-robot-a-voice.md).

## When to use it

| You have | Take | Why |
|---|---|---|
| **Raspberry Pi 5, English,** German, Spanish or Japanese | [Moonshine](https://github.com/moonshine-ai/moonshine) Small Streaming | listens while the person still talks, so the text is there half a second after the detector has found the end of the phrase [1]. Arabic, Mandarin, Tagalog and Vietnamese have the smaller Tiny |
| **Jetson, English or a European language** | Parakeet TDT 0.6B, v2 for English, v3 for 25 languages | about 0.1 s for a sentence on a Thor [2]; it sets full stops, which tell whether somebody has finished |
| **Bangla, Hindi or another of 75 languages on a small computer** | [TinyASR](https://github.com/dkaraush/tinyasr), or Vosk's small model | 14.4 % wrong words in Bangla with a file of 34 MiB [3] |
| **A PC with a graphics card, many languages, long recordings** | Whisper large-v3-turbo with faster-whisper | one model for all, eight times as fast as large by OpenAI's count [4] |
| **Twenty fixed orders** | any of them, and your own list of sentences to compare with | no language model needed. On an ESP32: [ESP-SR](../../software/firmware/esp-sr.md) |

What to take is our own judgement from the figures below; we have not run them on a robot.

**Why not Whisper on a small robot?** It always computes a window of 30 seconds, even for "stop", and it starts only when the person has finished [1].

## How fast, how good

**Raspberry Pi 5,** its processor only, English. "Wrong" is the share of wrong words, the average of eight public tests.

| Model | Wrong | From the moment when the detector finds the end of the phrase | Memory |
|---|---|---|---|
| Moonshine Tiny Streaming | 12.0 % | 0.24 s | |
| **Moonshine Small Streaming** | 7.8 % | 0.53 s | |
| Moonshine Medium Streaming | 6.7 % | 0.80 s | |
| Whisper tiny | 12.8 % | 5.9 s | 0.6 GB [5] |
| Whisper small | 8.6 % | 10.4 s | |

All times are Moonshine's own, with faster-whisper for Whisper [1]. **Others measured Whisper faster than its rival did:** a researcher at Syracuse University got about 1.1 to 1.6 s for `tiny.en` and 2.1 to 3.0 s for `base.en` with faster-whisper and
int8, on ten short sentences and three different Pi 5 (read from the chart) [5]. Google's demo needs 0.39 s with an older Moonshine Tiny on the same Pi [6]. So Moonshine wins, but not by a factor of 20. It says itself that its figures for the Pi are from before a repair, so today it may be quicker still.

- **Parakeet v3 on a Pi 5** takes about half the length of the sentence and 3.3 GB, measured by one user with a public tool [7]. It works, but leaves little room beside a language model.
- **Jetson Orin Nano:** 20 seconds of speech with `base.en` took 2.55 s in PyTorch and 0.86 s with NVIDIA's WhisperTRT [8]. That project has slept since October 2024. For turbo on an Orin we found no measurement that names its settings.
- **Whisper's memory in whisper.cpp:** tiny 273 MB, base 388 MB, small 852 MB, medium 2.1 GB, large 3.9 GB [9].
- **TinyASR's footprint:** INT4 Zipformer packs are 30 to 38 MiB on disk and use about 120 MiB of RAM when loaded (~2–3 MiB streaming audio buffer, maker's figures), built in Rust with C headers and WebAssembly support [3]. That fits phones, browsers, Raspberry Pi and PCs, **not** an ESP32-S3 with 8 MB PSRAM. On Hugging Face, [`thoratsr7/TinyASR`](https://huggingface.co/thoratsr7/TinyASR) is a community companion repository (its card still says GPL-3.0, the licence before 2026-12-29) that mirrors the INT4 packs and adds unwrapped float32 checkpoints (`model.safetensors` and `model.dequantized.safetensors`), tokenizers and manifests for fine-tuning and inspection [3].
- **Far away or while driving** every figure gets much worse: [what "5 m" is worth](../../guides/choose-ears-for-a-robot.md#what-5-m-is-worth).

## Bangla

**No size of Whisper is usable as it comes.** Counted by the makers of TinyASR on the test set FLEURS, small gets 114 % of the words wrong (it also invents words), turbo 92 % and large-v3 75 % [3]. OpenAI's own paper has over 100 % for every older size [10]. What works:

| Model | Wrong on FLEURS | Size | Streaming | Licence |
|---|---|---|---|---|
| **TinyASR, `bn`** | 14.4 % [3] | 34 MiB | yes | Apache-2.0, model included [3] |
| Vosk small streaming `bn`, runs in sherpa-onnx | 20.6 % [11] | 94 MB | yes | Apache-2.0 |
| [Bengali.AI's Whisper medium](https://huggingface.co/bengaliAI/tugstugi_bengaliai-asr_whisper-medium) | 16.1 % [12] | as Whisper medium | no | Apache-2.0 |

The first two are the makers' own figures, the third comes from the maker of another recogniser. TinyASR counted 400 sentences of FLEURS, and each cleaned the text in its own way, so a few points of difference say nothing. We ran the Vosk model on a PC (Core i7-13700K, four threads): it needed 0.03 s for each second of speech.

## Setup

```bash
pip install moonshine-voice && moonshine-voice mic --language en      # 0.1.6; Linux with ARM64 included
pip install sherpa-onnx                                               # 2.0.4; Vosk, Parakeet and Moonshine models, wake words, voices
pip install faster-whisper                                            # 1.2.1; on a PC
```

- **whisper.cpp** 1.9.6 is built from source: `cmake -B build -DGGML_CUDA=1 && cmake --build build -j` for a graphics chip, without the option for a processor [9].
- **Parakeet on a Jetson:** [Speech Basis](https://github.com/jetsonhacks/speech-basis) builds it for JetPack 7.2 [2], and NVIDIA has the container [nemo-speech.cpp](https://catalog.ngc.nvidia.com/orgs/nvidia/containers/nemo-speech.cpp).
- **Do not start with NVIDIA Riva on an Orin.** With JetPack 7.2 it did not fit, and NVIDIA's own staff pointed to nemo-speech.cpp instead, which also answers Riva's programs [13].

## How an agent works with it

- **ROS 2:** [whisper_ros](https://github.com/AI4ROS/whisper_ros) 4.0.16 (MIT) offers the action `/whisper/listen`; [tinyasr_ros](https://github.com/AI4ROS/tinyasr_ros) 1.1.0 (GPL-3.0) does the same job with TinyASR. Both come from the same people and are built from source.
- **From a program:** whisper.cpp, nemo-speech.cpp and faster-whisper's helpers all have a small web server, so the recogniser can move from the robot to a PC without new code.

## Traps

- **It writes words that nobody said.** On noise and silence Whisper likes "Thanks for watching". Put a [detector of speech](wake-words.md#is-somebody-speaking) in front, and throw away such sentences: [chatbot_ros](https://github.com/AI4ROS/chatbot_ros) has a list.
- **faster-whisper runs on a Jetson's processor only.** Its engine CTranslate2 has no ready ARM64 package with CUDA; you build it yourself [14]. whisper.cpp is less work there.
- **A distilled model for short clips only:** `distil-small.en` got 8 % wrong on short sentences and 62 % on clips of one to two minutes [5].
- **Old Moonshine models are not free for a product.** The streaming ones and all English ones are MIT; the older ones, among them the only ones for Korean and Ukrainian, have the Moonshine Community License: business use only after you register, and only below $1 million of sales a year [1].
- **`whisper_ros` listens for English** until you set `transcription.language`.
- **TinyASR changed its licence on 2026-12-29,** from GPL-3.0 to Apache-2.0, models included [3]. Copies and ports made earlier may still say GPL; `tinyasr_ros` has a licence of its own (GPL-3.0). It is also young: we found no numbered release.

## Alternatives

- **On a microcontroller (ESP32-S3 or ESP32-P4):** [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md) compares [ESP-SR](../../software/firmware/esp-sr.md) (fixed commands), [Edge Impulse keyword spotting](../../software/firmware/edge-impulse-kws.md) (custom words in any language) and [Oído](oido.md) / `esp32-pie-asr` / `whistle-esp32` (on-chip open-vocabulary English/European STT).
- **NVIDIA Nemotron 3.5 ASR Streaming 0.6B:** 32 languages and regions ready, Hindi among them, no Bangla. Its licence, OpenMDW-1.1, allows products.
- **Speech-to-Phrase,** for Home Assistant only: it knows a list of sentences and nothing else, and is quick for that reason.
- **A cloud service** knows most languages and accents. When that is right: [cloud or on board](../../guides/give-a-robot-a-voice.md#cloud-or-on-board).

## Sources

1. [Moonshine: against Whisper](https://moonshine-voice.readthedocs.io/en/latest/moonshine-vs-whisper/), [how it was measured](https://moonshine-voice.readthedocs.io/en/latest/using/benchmarks/) and [licence](https://github.com/moonshine-ai/moonshine/blob/main/LICENSE), accessed 2026-12-29
2. [Speech Basis: the pipeline and the models](https://github.com/jetsonhacks/speech-basis/blob/main/docs/pipeline.md), accessed 2026-12-29
3. [TinyASR: README](https://github.com/dkaraush/tinyasr), [full benchmark](https://dkaraush.github.io/tinyasr/benchmark.html) and [community float32 checkpoints (`thoratsr7/TinyASR`)](https://huggingface.co/thoratsr7/TinyASR), accessed 2026-12-31
4. [Whisper: README, models and licence](https://github.com/openai/whisper), accessed 2026-12-29
5. [Yue Cao: Whisper on Raspberry Pi 4 and 5, slides of SEC 2025](https://botyue.github.io/docs_25/paper_slides/SEC25_RaspPi_slides.pdf), accessed 2026-12-29
6. [Google AI Edge: Reachy voice robot on a Raspberry Pi 5](https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert_lm/reachy-voice-robot), accessed 2026-12-29
7. [GOESB: open benchmark of speech recognition, data of the leaderboard](https://www.goesb.com/leaderboard), CC BY 4.0, accessed 2026-12-29
8. [NVIDIA: WhisperTRT](https://github.com/NVIDIA-AI-IOT/whisper_trt), accessed 2026-12-29
9. [whisper.cpp: README and releases](https://github.com/ggml-org/whisper.cpp), accessed 2026-12-29
10. [Whisper paper, table 13](https://arxiv.org/abs/2212.04356), accessed 2026-12-29
11. [Vosk: small streaming model for Bengali](https://huggingface.co/alphacep/vosk-model-small-streaming-bn), accessed 2026-12-29
12. [KothaGemma: Bangla recognisers compared by the maker of one of them](https://huggingface.co/nehsan/KothaGemma), accessed 2026-12-29
13. [NVIDIA forum: Riva for the Orin Nano with JetPack 7.2](https://forums.developer.nvidia.com/t/nvidia-riva-support-for-jetson-orin-nano-with-jetpack-7-2/378939), accessed 2026-12-29
14. [CTranslate2: installation, NVIDIA Jetson](https://opennmt.net/CTranslate2/installation.html), accessed 2026-12-29
