**[Leer en español](README.es.md)**

# How I build AI agents

An assistant that books appointments or drafts quotes is easy to demo and hard to trust. This is how I work so that it can be trusted: what the AI may do, what it may not, who decides, and how I check it.

**Do you run a company?** Go straight to [the ten questions](docs/en/5-for-companies.md): three minutes, no technical knowledge needed.

I'm [Fernando Irún](https://github.com/fernandoirun). I build agents, and before that I did a security internship at Kyndryl. What I explain here comes from two [Legium](https://legium.studio) applications: one for a [beauty centre](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.md), which my business partner Daniel Alarcón and I build together, and one for an [electrical installer](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.md), which he built. [Who did what](#who-did-what) is at the end.

Two words that come up all the time. An **agent** is an assistant that, besides answering, gets things ready: an appointment, a quote. The **model** is the artificial intelligence inside it, the part that reads and proposes.

**Someone tries to fool the assistant, twice** (29 seconds):

https://github.com/user-attachments/assets/01f33c5a-8e6c-4a89-8240-4850df000877

## The whole guide in five lines

1. **The model proposes, the program checks, a person decides.**
2. **What someone may not see never reaches the model.** What is not there cannot leak.
3. **Text from outside is information, not instructions.**
4. **The safest action is the one that does not exist.**
5. **If the AI goes down, work goes on.**

## Chapters

| | You will find | Reading time |
|---|---|---|
| [1. What happens when you ask](docs/en/1-anatomy.md) | One request, from the phone to the diary, step by step | 5 min |
| [2. Skills](docs/en/2-skills.md) | How to teach an agent a job, and how I write each one | 4 min |
| [3. Security](docs/en/3-security.md) | What stops it when somebody fools it, and what I do not claim | 6 min |
| [4. Testing](docs/en/4-testing.md) | An exam with answers, and the three times the exam was wrong | 5 min |
| [5. For companies](docs/en/5-for-companies.md) | Ten questions to ask before letting an agent in. No technical knowledge needed | 3 min |

If you are going to interview me and have three minutes: [who did what](#who-did-what), [what I do not claim](docs/en/3-security.md#what-i-do-not-claim) and [the three times the exam was wrong](docs/en/4-testing.md#the-exam-was-wrong-three-times).

## Try it

[`example/`](example) has a complete skill for an invented electrical company, its price list, an exam of 12 cases and the answers of two models. It runs with Python, with no AI and no keys:

```bash
python tools/check_skill.py example/quote-draft   # is the skill well written?
python tools/score.py                             # how did each model do?
```

## What is here and what is not

**Here:** the method, a full example, videos of the real applications running on invented data, and the limits I know of.

**Not here:** client code, the internal instructions of their assistants, anybody's data, or details that would help someone attack them.

Where the code is open: [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent) (drafts email replies and cannot send without approval), [self-hosted-automation-stack](https://github.com/fernandoirun/self-hosted-automation-stack) (the same idea as a whole service, with n8n, Postgres, backups and alerts), [husk](https://github.com/fernandoirun/husk) (a minimal agent) and [husksec](https://github.com/fernandoirun/husksec) (its security layer).

## Who did what

- **Beauty centre's assistant.** Daniel built the first version: the chat, the closed list of actions with its confirmation, the memory, the permissions and the encryption. I built the skills, the current instructions, the shield against manipulation (on Daniel's base, which already treated outside data as information), the log that shows tampering, the attack tests and the spoken replies.
- **Maxwell.** Daniel designed and built it, including the engine that turns sketches into diagrams. I helped with maintenance quotes, documentation and the commercial side.
- **This guide and its example.** Mine: what it covers, the decisions and the tests. I worked on the text and the code with Claude, and I answer for every line. The applications are built with AI tools too, Claude Code above all.

## Licence

The code and the example, [MIT](LICENSE). Use them.
