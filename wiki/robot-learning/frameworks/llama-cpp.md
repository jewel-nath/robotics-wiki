---
type: tool
name: llama.cpp and Ollama
summary: "Run a small language model on the robot's own computer: llama.cpp for a robot, because you set every limit yourself, Ollama to try models on a PC; measured words a second on a Raspberry Pi 5, a Jetson and a Mac, the bridge from words to robot actions through tools, and Google's LiteRT-LM, twice as fast on a Pi."
tags: [voice, edge-ai, raspberry-pi, jetson, ros2, ai-agents]
keywords: [llama.cpp, llama-cpp, llama-server, ollama, litert-lm, gguf, llm, small-language-model, gemma-4, e2b, e4b, nemotron, bolt, qwen, tokens-per-second, tool-calling, function-calling, json-schema, grammar, llama_ros, rai, context-length, keep-alive, apple-silicon, quantization]
kind: framework
area: learning
support:
license: MIT
links: {repo: "https://github.com/ggml-org/llama.cpp", docs: "https://github.com/ggml-org/llama.cpp/tree/master/tools/server", site: "https://ollama.com"}
version: {tested: , latest: 1.2.0, as_of: 2026-12-29}
platforms: [linux, windows, macos]
agent_access: api
registry:
evidence: researched
last_verified: 2026-12-29
---

# llama.cpp and Ollama

Both run open language models on your own computer and answer over HTTP, in the form that OpenAI made common. A robot uses them to turn "bring me the red box" into a call of one of its own functions, and to find words for an answer.
What else a talking robot needs: [Give a robot a voice](../../guides/give-a-robot-a-voice.md).

## When to use it

| Where | Take | Why |
|---|---|---|
| **On the robot** | **llama.cpp**, its `llama-server` | one program; you choose the model file, the context, the threads and what stays in memory. Builds for a processor, CUDA, Metal and Vulkan |
| **To try models on a PC** | **Ollama** 0.40 | fetches a model by name with one command. It has a ready package for JetPack 6 and a plain one for ARM64; we found none for JetPack 7 [1] |
| **Gemma on a Raspberry Pi 5** | [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) from Google | twice as fast there, with a third of the memory (below) |
| **Many robots, one server** | vLLM on a PC | made for many questions at once |

**Do you need a language model?** For twenty fixed orders, no: compare the text with your list. That is quicker, always gives the same answer, and leaves the memory to the cameras. Take a model when people may say things in their own words, or want to talk.

## How fast

People speak about 150 words a minute, and a token has about 4.2 letters [2]. So a voice needs 3 to 4 tokens a second (computed). **What people wait for is the time before the first word,** and that grows with the length of your prompt.

| Computer | Model | Reads the prompt | Writes | Measured by |
|---|---|---|---|---|
| Raspberry Pi 5, 8 GB | Gemma 4 E2B, llama.cpp, Q4_0 | 24 tokens/s | 4 tokens/s, 4.4 GB | Google [2] |
| | **the same, LiteRT-LM** | **99** | **9,** 1.4 GB | Google, whose program it is [2] |
| | Llama 3.2 3B | | 4.6; 4.9 on a Pi 5 with 16 GB | Jeff Geerling [3] |
| Jetson Orin Nano Super | Cosmos-Reason2 2B, llama.cpp, Q4_K_M | first token after 33 ms | 38 | one user [4] |
| Jetson Orin NX 16 GB | Gemma 4 E2B; E4B, llama.cpp, Q4_0 | 1,022; 555 | 38; 19 | the author of a rival program [5] |
| Mac with M4; M4 Pro | a 7B model, Q4_0 | 221; 440 | 24; 51 | llama.cpp's own list [6] |

- **On a Pi 5 a prompt of 500 tokens costs about 20 s in llama.cpp and 5 s in LiteRT-LM** (computed), before the first word. Keep the start of the prompt the same in each turn: the server then reads only what is new.
- The Jetsons ran at their highest power with fixed clocks. In a closed body on a battery they are slower.
- Models change every month. Take the newest small one that can call tools, and test it with your own thirty sentences.

## From words to actions

1. **Write the robot's skills as tools:** `go_to(place)`, `pick(thing)`, `stop()`. Few, large, with clear names. Both programs let the model answer with a call instead of text.
2. **Your own code checks the call,** its values and whether the robot may do it now. Only then does it start a ROS 2 action. **The model never sets a speed, a motor or an angle,** and it does not hold the stop:
   [what must never be left to a language model](../../papers/language.md#what-must-never-be-left-to-a-language-model).
3. **Let the robot ask back** before it moves something: "Shall I pick up the red box?"
4. **Give the result back in words,** so that the model can say what happened.

**How well a small model chooses:** in the test of [Speech Basis](https://github.com/jetsonhacks/speech-basis), with seven tools and 69 lines as one conversation, NVIDIA's Nemotron 3.5 Bolt E4B was right in 62 to 67 and Gemma 4 E2B in 53 to 58 [7]. So **about one line in five went wrong** with the model
that fits into 8 GB. The same test shows what helps: a short prompt, no sums and no dates left to the model, and tool results that stay in the history.

If the answer must have a fixed form, llama-server can force it with a JSON schema. That makes the form right, not the content.

## Setup

```bash
git clone https://github.com/ggml-org/llama.cpp && cd llama.cpp
cmake -B build -DGGML_CUDA=ON && cmake --build build --config Release -j      # without the option on a Raspberry Pi
./build/bin/llama-server -hf ggml-org/gemma-4-E2B-it-GGUF:Q4_0 --no-mmproj -c 4096 --reasoning off --port 8080
```

**Name the size, here `:Q4_0` (2.8 GB).** Without it the server falls back to the first file of this repository, 9.3 GB [9]. `--reasoning off` matters for a voice: a model that thinks first is silent for that time. For a Raspberry Pi: `uv tool install litert-lm` [8].

## How an agent works with it

- **ROS 2:** [llama_ros](https://github.com/AI4ROS/llama_ros) 6.2.8 (MIT) puts llama.cpp behind actions and services, Humble to Lyrical, from source. [chatbot_ros](https://github.com/AI4ROS/chatbot_ros) joins it with ears and a voice.
- **[RAI](https://github.com/RobotecAI/rai)** 2.12.4 (Apache-2.0): agents for ROS 2 Jazzy that find topics, services and actions themselves and use them as tools. Good to try ideas in simulation. For a real robot give it few tools.
- **MCP:** a robot can offer its skills to any agent this way. [Robot software with AI](../../build-with-ai/robot-software/README.md).

## Traps

- **Ollama gives the model little room.** With less than 24 GB of graphics memory it is 4,096 tokens for your rules, the tools and the talk together [1]. `OLLAMA_CONTEXT_LENGTH` raises it, and costs memory.
- **Ollama throws the model out after 5 minutes,** and the next question waits until it is loaded again. Set `OLLAMA_KEEP_ALIVE=-1` on a robot [1].
- **Not every model in Ollama runs at home.** Some run in its maker's cloud, and then what people say leaves the house. `OLLAMA_NO_CLOUD=1` switches that off [1].
- **llama-server takes the model's whole context** unless you say `-c` [9]. On a board that shares its memory with the cameras this may be too much.
- **Neither asks for a password.** Both listen only on the computer itself at first. Before you open them to the network with `0.0.0.0`, put a firewall or a key in front.
- **llama.cpp has several nightly builds a day,** with numbers such as b13774. Take a numbered release instead, v1.2.0 of 16 December 2026 at the time of writing: `git checkout v1.2.0` before you build [10].
- **People can talk the model into things.** [RoboPAIR](../../papers/safety.md#robopair) did it with three robots. Limits belong below the model.

## Alternatives

TensorRT Edge-LLM, NVIDIA's own for the Jetson, was faster than llama.cpp on an Orin Nano (60 against 38 tokens a second, not at the same settings), but the tester had to change the kernel's settings and the model to start it [4].

## Sources

1. [Ollama: questions and answers](https://docs.ollama.com/faq), [context length](https://docs.ollama.com/context-length) and [release 0.40.26](https://github.com/ollama/ollama/releases/tag/v0.40.26), accessed 2026-12-29
2. [Raspberry Pi: LiteRT and Gemma on a Raspberry Pi, 2026-08-11](https://www.raspberrypi.com/news/mastering-edge-ai-on-raspberry-pi-with-litert-and-gemma/), accessed 2026-12-29
3. [Jeff Geerling: AI benchmarks](https://github.com/geerlingguy/ai-benchmarks), accessed 2026-12-29
4. [Jetson Orin Nano benchmarks, JetPack 6.2.2](https://github.com/hokwangchoi/jetson-orin-nano-benchmarks), accessed 2026-12-29
5. [Little Gemma: README, comparison with llama.cpp of 2026-09-06](https://github.com/cortexist/little-gemma), accessed 2026-12-29
6. [llama.cpp on Apple's chips](https://github.com/ggml-org/llama.cpp/discussions/4167), accessed 2026-12-29
7. [Speech Basis: the assistant and its tools](https://github.com/jetsonhacks/speech-basis/blob/main/demos/assistant/README.md), accessed 2026-12-29
8. [LiteRT-LM: README](https://github.com/google-ai-edge/LiteRT-LM), accessed 2026-12-29
9. [llama-server: README](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) and [the files of Gemma 4 E2B](https://huggingface.co/ggml-org/gemma-4-E2B-it-GGUF/tree/main), accessed 2026-12-29
10. [llama.cpp: release v1.2.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0), accessed 2026-12-29
