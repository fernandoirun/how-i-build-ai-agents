**[Leer en español](README.es.md)**

# How I build AI agents

This guide explains how I build assistants that book appointments or draft quotes, and what I do so that people can trust them every day. It covers what I let the AI do, what a person has to approve and how I test it.

If you run a company, go straight to [the ten questions](docs/en/5-for-companies.md). They take three minutes and you don't need technical knowledge.

I'm [Fernando Irún](https://github.com/fernandoirun). I build agents, and before that I did a security internship at Kyndryl. What I explain here comes from two [Legium](https://legium.studio) applications: one for a [beauty centre](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.md), which my business partner Daniel Alarcón and I build together, and one for an [electrical installer](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.md), which he built. [Who did what](#who-did-what) is at the end.

I use two words all the time. An **agent** is an assistant that, besides answering, prepares things like an appointment or a quote. The **model** is the artificial intelligence inside it, the part that reads and proposes.

Two attempts to fool the assistant (29 seconds):

https://github.com/user-attachments/assets/01f33c5a-8e6c-4a89-8240-4850df000877

## Summary

1. The model only makes proposals. The program checks them and a person decides.
2. The model never receives what the person asking isn't allowed to see, so it can't leak it.
3. Text that comes from outside is marked as information, because it can carry false instructions.
4. There are things the assistant can't even ask for, like deleting a client for good or giving someone access.
5. If the AI goes down, people can keep working by hand.

## Chapters

| | You will find | Reading time |
|---|---|---|
| [1. How a request works](docs/en/1-anatomy.md) | One request, from the phone to the diary, step by step | 5 min |
| [2. Skills](docs/en/2-skills.md) | How to teach an agent a job, and how I write each one | 4 min |
| [3. Security](docs/en/3-security.md) | What stops it when somebody fools it, and its limits | 6 min |
| [4. Testing](docs/en/4-testing.md) | An exam with its answers, and what I had to fix in it | 5 min |
| [5. For companies](docs/en/5-for-companies.md) | Ten questions to ask before letting an agent in. No technical knowledge needed | 3 min |

If you only have three minutes, read [who did what](#who-did-what), the [security limits](docs/en/3-security.md#limits) and the [mistakes in the exam](docs/en/4-testing.md#mistakes-in-the-exam).

## Try it

[`example/`](example) has a complete skill for an invented electrical company, its price list, an exam of 12 cases and the answers of two models. It runs with Python, with no AI and no keys:

```bash
python tools/check_skill.py example/quote-draft   # is the skill well written?
python tools/score.py                             # how did each model do?
```

## Contents

This repository has the method, a full example, videos of the real applications running on invented data, and the limits I know of. It doesn't have client code, the internal instructions of their assistants, anybody's data, or details that would help someone attack them.

The code is open in [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent) (drafts email replies and cannot send without approval), [self-hosted-automation-stack](https://github.com/fernandoirun/self-hosted-automation-stack) (the same idea as a whole service, with n8n, Postgres, backups and alerts), [husk](https://github.com/fernandoirun/husk) (a minimal agent) and [husksec](https://github.com/fernandoirun/husksec) (its security layer).

## Who did what

- **Beauty centre's assistant.** Daniel built the first version: the chat, the closed list of actions with its confirmation, the memory, the permissions and the encryption. I built the skills, the current instructions, the shield against manipulation (on Daniel's base, which already treated outside data as information), the log that shows tampering, the attack tests and the spoken replies.
- **Maxwell.** Daniel designed and built it, including the engine that turns sketches into diagrams. I helped with maintenance quotes, documentation and the commercial side.
- **This guide and its example.** They are mine: what it covers, the decisions and the tests.

## Licence

The code and the example are under the [MIT](LICENSE) licence, so you can use them.
