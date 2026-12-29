---
type: guide
name: What a robot may record in a home
summary: "For a robot with a camera or a microphone in a flat: what it should keep, where pictures may go, whom to ask first, when the EU's data protection law fits and when not, and what changes once you publish a dataset or give the robot to somebody else."
tags: [computer-vision, safety, lerobot, deployment, bangladesh]
keywords: [privacy, data-protection, gdpr, camera, webcam, microphone, video, recording, consent, visitors, cleaner, children, household-exemption, edpb, face-recognition, biometric, cloud, dataset, hugging-face, home-robot, roomba, personal-data-protection-act]
question: What may my robot record in a home, where may the pictures go, and whom must I ask?
options: []
recommendation: "Work on the live picture and store nothing. When you must record, for a dataset or to find a fault: ask everybody who can come into the picture, keep it on your own computer, and delete it on a day that you fix beforehand. Never publish a home's recordings without a yes from each person in them."
evidence: researched
last_verified: 2026-12-25
---

# What a robot may record in a home

> **This is no legal advice.** We read the EU's law, the guidelines of its data protection authorities and reports on two other cases; we are no lawyers. Countries add rules of their own.
> Before you sell a robot with a camera, or put one where strangers live or work, ask the data protection authority of your country or a lawyer.

For somebody whose robot drives through a flat with a camera or a microphone. A camera on wheels sees more than one on a wall: the bathroom, the letters on the table, the neighbour in the open door.

## Short answer

1. **Look, and do not keep.** Driving, mapping with a lidar and finding a marker need the picture for a moment only. Store none.
2. **Must it record?** Then everybody who can come into the picture knows it before, and has said yes. For a child a parent says it, and the child may still say no.
3. **Keep it at home:** on your own disk, with a password, and with a day on which it is deleted.
4. **No sound,** unless the job needs it.
5. **Published is published.** A dataset on the internet is out of your hands, and the private use that protected you until then is over [1].

These five are the wiki's own advice, stricter than the law in a flat of your own.

## When the EU's law fits

The law is the GDPR. It leaves out what a person does "in the course of a purely personal or household activity" (Art. 2(2)(c)) [3]. The authorities read that narrowly [1]:

| Your robot | Does the GDPR fit? |
|---|---|
| films only inside your own home, for yourself, with your family in the picture | mostly not. It depends on the whole case: how you know the people, how much you film, what harm it can do [1] |
| records all the time and sees a street, a shared stairway or a neighbour's garden, even in part | yes [1][2] |
| films people who are not of your household, such as a cleaner or a craftsman | expect yes. Bavaria's authority asks for a notice to them [4] |
| its pictures are on the internet for anybody | yes [1] |
| belongs to a company, or stands in a shop, a school or a care home | yes: the exception is for private persons [3] |
| you sell or lend it, and its pictures reach your server | yes, for you, even when its user is a private person (recital 18) [3] |

**Not settled:** a daughter filmed her mother, who lived in the same house, in the kitchen without telling her. Germany's highest civil court asked the EU's court in September 2026 how far the exception reaches, and whether a
recording is unlawful only because nobody was told [5]. We found no answer yet. Tell people, and the question does not come up.

## What the law then asks for

- **A reason,** and no milder way to reach it (Art. 5 and 6) [3]. "The dataset might be useful one day" is none.
- **Tell people when you record:** who you are, what for, who gets it, how long you keep it (Art. 13) [3]. For a camera on a wall that is a sign at the door [2]. For a robot, a label on it and a word to each visitor is our advice.
- **As little as possible, as short as possible** (Art. 5(1)) [3]. For cameras that guard something the authorities think of a few days. The longer you keep it, above all
  beyond 72 hours, the better your reason must be [1][2].
- **Settings that protect from the start** (Art. 25) [3]: recording is off until somebody switches it on.
- **Recognising faces** is a case of its own. Data that tell who somebody is by the face are forbidden without a special ground, mostly an explicit yes (Art. 9) [3]. The camera sees guests too, so each guest must have agreed [2].
  "There is a person" needs no name: stay with that.
- **Sound can be a crime.** In Germany, recording what somebody says in private can be one (section 201 of the criminal code) [4].

**In Bangladesh** the Personal Data Protection Act 2026 is in force, counted from 6 November 2025. Fines and complaints start on a later day, and the detailed rules are still missing [6]. A guide to it says that somebody under 18 needs the yes of a
parent [7]. We read lawyers' summaries, not the act, and found nothing there on cameras at home: ask before you rely on it.

## Where pictures leak

Test versions of a robot vacuum recorded homes in 2020, with paid people who had agreed. The pictures went to a company that labels data, and from there to workers in other countries. Some of them posted pictures in closed groups on the internet,
one of a woman on the toilet [8]. The maker had passed on more than 2 million pictures [8]. Nobody broke in: **each hand that a picture goes through is a place where it can leak.**

| Place | What to do |
|---|---|
| **A dataset with LeRobot** | it uploads by itself, and in public, unless you say no: `--dataset.push_to_hub=false`, or `--dataset.private=true`. [Local only, or the Hub](../../skills/learn-robot-learning/references/lerobot-recording.md#local-only-or-the-hub) |
| **A model in the cloud** that gets each picture | the pictures leave the flat all day. Read what the service keeps, tell the people, or take a [model that runs at home](choose-a-robot-computer.md) |
| **A speech service in the cloud** that gets each word | what people say leaves the flat. Ears and voice also [run at home](give-a-robot-a-voice.md) |
| **A bag file for finding a fault** | leave the camera's topics out of `ros2 bag record` when the fault is in the driving |
| **A web page that shows the camera** | a password, and no port open to the internet. [Access from outside](../../skills/ops-fleet/references/remote-access.md) |
| **The robot itself,** sold, lent or stolen | wipe its card first |

## Before you record

1. [ ] **Write one sentence:** what you record, what for, until when. No sentence, no recording.
2. [ ] **Set the scene.** Bathroom and bedroom doors shut; letters, screens, medicine and photos out of the picture. Window and front door behind the robot.
3. [ ] **Ask each person,** and show them a picture as the robot sees it. A cleaner or a carer finds it hard to say no to the person who pays them: record on a day when they are not there.
4. [ ] **Show that it records:** a light or a sign on the robot that is on whenever a picture is stored.
5. [ ] **Look through it all** before it goes to anybody else. Cut out each person who did not agree. Blurring a face does not hide who it is from those who know the room.
6. [ ] **Delete it on the day** that you wrote down, also from backups, and when somebody takes the yes back.

## When the answer changes

- **You sell the robot.** Its radio and the coming Cyber Resilience Act bring rules on security too: [what a robot must meet](what-a-robot-must-meet-before-it-is-sold.md).
- **It works for people who cannot well agree,** such as in care: only with the authority's or a lawyer's word. [Ideas for care](../applications/health-and-care.md).
- **The robot needs to know that somebody is there, and no picture.** [A camera that thinks](choose-a-camera-that-thinks.md) sends out one line of text. Look whether its radio can be left out, as in the HUSKYLENS 2.
- **A camera is not needed at all.** A [lidar](choose-a-lidar-and-a-depth-camera.md) maps the flat and finds legs without a face.

## Sources

1. [European Data Protection Board: Guidelines 3/2019 on video devices, version 2.0](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_201903_video_devices_en_0.pdf), paragraphs 11 to 14 and 121, accessed 2026-12-25
2. [European Data Protection Board: video devices and data protection, factsheet of December 2026](https://www.edpb.europa.eu/system/files/2026-12/edpb_factsheet_video_devices_and_dp_final_v2_new.pdf), accessed 2026-12-25
3. [Regulation (EU) 2016/679, GDPR](https://publications.europa.eu/resource/celex/32016R0679), accessed 2026-12-25
4. [Bavarian data protection authority: cameras of private persons](https://lda.bayern.de/media/Informationen_zur_Videoueberwachung_durch_Privatpersonen.pdf), February 2026, in German, accessed 2026-12-25
5. [beck-aktuell: the court's questions on the household exception, I ZR 256/25 and I ZR 289/25](https://www.beck-aktuell.de/heute-im-recht/rechtsprechung/bgh-izr25625-izr28925-dsgvo-haushaltsausnahme-eugh-vorlage-reichweite-2026-09-17), 17 September 2026, in German, accessed 2026-12-25
6. [BD Advocacy: Personal Data Protection Act 2026, what is in force](https://bdadvocacy.com/legal-updates/personal-data-protection-act-2026-in-force/), 22 November 2026, accessed 2026-12-25
7. [BD Advocacy: guide to the Personal Data Protection Act 2026](https://bdadvocacy.com/guides/personal-data-protection-act-2026-compliance-bangladesh/), accessed 2026-12-25
8. [MIT Technology Review: a Roomba recorded a woman on the toilet](https://www.technologyreview.com/2022/12/19/1065306/roomba-irobot-robot-vacuums-artificial-intelligence-training-data-privacy/), 2022-12-19, accessed 2026-12-25
