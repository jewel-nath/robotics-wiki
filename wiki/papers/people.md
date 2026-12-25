---
type: paper-topic
name: People
summary: "What people read from a robot: timing, gaze and small gestures, arrows on the floor, moods without a face, motor noise, and when a talking robot should answer."
tags: [voice, faces-screens, ai-agents, safety]
keywords: [human-robot-interaction, hri, expressive-motion, emotions, animation, legibility, turn-taking, conversation, noise, sound, gestures, social-robot, desk-robot]
picks: [motion-timing, general-turn-taking, projected-arrows]
evidence: researched
last_verified: 2026-12-25
---

# People

People see a character in anything that moves. These papers tried out which movements, sounds and pauses they understand, and most ideas cost no part at all.

## Try this first

- **Any robot:** change the timing before you add a face. No stop on the way, and slow at the end.
- **A robot that talks:** the pause before its answer is what people notice. Use a model that hears the end of a sentence, not a timer.
- **A robot that drives among people:** show the way. In the study on arrows, a robot without any sign was the one that people did not accept [1].
- **A small robot with moods:** choose three or four that are far apart, and ask five people what they see.

<!-- index:start -->
## The papers

### Motion timing

**Do not stop on the way, and if the speed must change, slow down towards the end: the same path then looks more confident and more natural.** Use it when an arm works in front of people and its path is already fixed. **Care:** People on the internet judged one arm. A pause made it look unsure, but not as if it carried something heavier.

Read first. *Expressive Robot Motion Timing*, Allan Zhou and others, UC Berkeley, 2018. [Paper](https://arxiv.org/abs/1802.01536). Shown on a real robot. Checked on 2026-12-25.

### General turn-taking models

**Let ready models judge from voice and words whether a person has finished, and prepare the answer before that moment.** Use it when your talking robot waits for silence, and so answers late or cuts people off. **Care:** Answers came after 1.5 in place of 2.7 seconds with 39 people. The language model and the voice still take time; two speakers only.

Read first. *Applying General Turn-taking Models to Conversational Human-Robot Interaction*, Gabriel Skantze and Bahar Irfan, KTH Royal Institute of Technology, 2025. [Paper](https://arxiv.org/abs/2501.08946). Shown on a real robot. Checked on 2026-12-25.

### Projected arrows

**Project the way ahead on the floor as arrows; if you have only lights, blink on the side where the robot will turn.** Use it when a robot drives among people who do not know it. **Care:** 229 people judged videos on the internet. Lights told them something only when the robot turned, not when it drove straight on.

Read first. *Hey Robot, Which Way Are You Going? Nonverbal Motion Legibility Cues for Human-Robot Spatial Interaction*, Nicholas J. Hetherington and others, University of British Columbia, 2021. [Paper](https://arxiv.org/abs/2104.02275), [code](https://github.com/njhetherington/commbot) (BSD-3-Clause). Shown on a real robot. Checked on 2026-12-25.

### Emotions of Reachy Mini

**Show a few clear moods and add a sound: from a head, two antennas and a turning body, people read anger, interest and sadness.** Use it when you design the moods of a robot without a real face. **Care:** 100 people watched short videos. 82 % knew anger, but almost nobody love, shame or disgust; good or bad mood was read more often.

*Emotional Expression in Low-Degrees-of-Freedom Robots: Assessing Perception with Reachy Mini*, Amit Rogel and others, Georgia Tech, 2026. [Paper](https://arxiv.org/abs/2605.12786). Shown on a real robot. In this wiki: [Reachy Mini](../robots/reachy-mini.md). Checked on 2026-12-25.

### ELEGNT

**Let the robot look at what it means, lean in or hesitate before it acts, when it talks, plays music or reminds somebody.** Use it when a lamp, an arm or another robot without a face lives with people. **Care:** 21 people of the company judged videos. For plain jobs such as lighting a photo the gain was unclear, and older people liked it less.

*ELEGNT: Expressive and Functional Movement Design for Non-anthropomorphic Robot*, Yuhan Hu and others, Apple, 2025. [Paper](https://arxiv.org/abs/2501.12493). Shown on a real robot. Checked on 2026-12-25.

### Disney's bipedal character

**Let an animator draw the motions, let a learned policy keep the balance, and mix the motions live with a remote control.** Use it when a walking robot should be a character and not only a machine. **Care:** Each kind of motion needed a policy of its own, which makes training long. No study asked people what they think of it.

*Design and Control of a Bipedal Robotic Character*, Ruben Grandia and others, Disney Research, 2025. [Paper](https://arxiv.org/abs/2501.05204). Shown in simulation and on a real robot. In this wiki: [Open Duck Mini v2](../robots/open-duck-mini.md). Checked on 2026-12-25.

### Turn-taking in a shopping mall

**Train the model that hears the end of a sentence on speech mixed with noise, run it on the spot, and keep cloud speech recognition as a second ear.** Use it when a talking robot stands in a loud place or has a slow network. **Care:** Tested in one Japanese mall. It answered faster and people rated it smoother, but they did not stay longer.

*A Noise-Robust Turn-Taking System for Real-World Dialogue Robots: A Field Experiment*, Koji Inoue and others, Kyoto University, 2025. [Paper](https://arxiv.org/abs/2503.06241). Shown on a real robot. Checked on 2026-12-25.

### GenEM

**Ask a language model first how a person would react, and only then let it write that as code from the robot's own functions.** Use it when you want new gestures from a sentence, such as "nod to the person who walks by". **Care:** 30 people judged videos. Not every try ran or was polite, so try the code before people see it.

*Generative Expressive Robot Behaviors using Large Language Models*, Karthik Mahadevan and others, Google DeepMind, 2024. [Paper](https://arxiv.org/abs/2401.14673), [site](https://generative-expressive-motion.github.io). Shown on a real robot. Checked on 2026-12-25.

### Robot sounds

**Judge a robot with its motor noise switched on, and make it quiet: people want to be near a noisy one less.** Use it when you show a robot in a film, or choose motors for a home or an office. **Care:** 182 people watched videos of five robots, with or without sound. Which noise is worst could not be shown.

*Robots Have Been Seen and Not Heard: Effects of Consequential Sounds on Human-Perception of Robots*, Aimee Allen and others, Monash University, 2024. [Paper](https://arxiv.org/abs/2406.02938), [site](https://aimeeallen.github.io/perception-of-robot-consequential-sounds/). Shown on a real robot. Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **They agree that moods come across roughly.** People told good from bad and calm from excited better than the feeling that was meant [2]. A designer
  should aim at that.
- **To stop or not to stop?** A pause on the way made an arm look unsure and less able [3]. ELEGNT uses hesitation and looks on purpose, so that
  the lamp seems to think, and people liked it when it talked or played music, but gained little when it only worked [4]. So a pause is a
  sign: use it when the robot really is unsure.
- **Sound helps and hurts.** Reachy Mini's moods were shown with sounds [2]. The noise of the motors, which nobody chose, made people less willing to
  be near a robot [5]. A silent film of a robot hides this.
- **A faster answer is liked, but does not hold people.** Two teams cut the wait and got better marks [6][7]. In the shopping mall visitors did not
  talk more or stay longer [7].
- **Mind how it was tested.** Six of the nine showed videos on a screen, two let people talk to the robot, one asked nobody. In a room, size and noise count too.

## Sources

1. [Hey Robot, Which Way Are You Going? Nonverbal Motion Legibility Cues for Human-Robot Spatial Interaction](https://arxiv.org/pdf/2104.02275), sections IV to VI, accessed 2026-12-25
2. [Emotional Expression in Low-Degrees-of-Freedom Robots: Assessing Perception with Reachy Mini](https://arxiv.org/html/2605.12786), sections IV and V, accessed 2026-12-25
3. [Expressive Robot Motion Timing](https://arxiv.org/html/1802.01536), sections 3 to 6, accessed 2026-12-25
4. [ELEGNT: Expressive and Functional Movement Design for Non-anthropomorphic Robot](https://arxiv.org/html/2501.12493), sections 4.4, 5 and 6, accessed 2026-12-25
5. [Robots Have Been Seen and Not Heard: Effects of Consequential Sounds on Human-Perception of Robots](https://arxiv.org/html/2406.02938), sections III to V, accessed 2026-12-25
6. [Applying General Turn-taking Models to Conversational Human-Robot Interaction](https://arxiv.org/html/2501.08946), sections VI to VIII, accessed 2026-12-25
7. [A Noise-Robust Turn-Taking System for Real-World Dialogue Robots: A Field Experiment](https://arxiv.org/html/2503.06241), sections IV and V, accessed 2026-12-25
