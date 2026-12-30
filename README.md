**[Leer en español](README.es.md)**

# How I build AI agents

Somebody at a [beauty centre](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.md) asks the assistant to move a client to Thursday, it leaves the change ready, and nothing moves until they press yes. Daniel Alarcón and I make that assistant at [Legium](https://legium.studio), our company, and most of this guide comes from it. The rest comes from the application of an [electrical installer](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.md), which Daniel built.

I'm [Fernando Irún](https://github.com/fernandoirun), and before this I did a security internship at Kyndryl, so there's a chapter about people trying to fool the agent. In this video they try twice (29 seconds, with invented data):

https://github.com/user-attachments/assets/01f33c5a-8e6c-4a89-8240-4850df000877

## Chapters

If you don't program and somebody wants to sell you an agent, go straight to [the ten questions](docs/en/5-for-companies.md).

1. [How a request works](docs/en/1-anatomy.md)
2. [Skills](docs/en/2-skills.md), which I use instead of one very long prompt
3. [Security](docs/en/3-security.md)
4. [Testing](docs/en/4-testing.md), with the exam where my skill did worse than a short prompt and [the mistakes I made marking it](docs/en/4-testing.md#mistakes-in-the-exam)
5. [For companies](docs/en/5-for-companies.md)

## The example

The skill from that exam is in [`example/`](example). It drafts quotes for an invented electrical company, and it comes with the price list, the 12 cases and everything two models answered. You only need Python:

```bash
python tools/check_skill.py example/quote-draft   # is the skill well written?
python tools/score.py                             # how did each model do?
```

I can't publish client code, but these agents are open. [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent) drafts replies to emails, and [self-hosted-automation-stack](https://github.com/fernandoirun/self-hosted-automation-stack) is the same idea with n8n, Postgres, backups and alerts. [husk](https://github.com/fernandoirun/husk) is a minimal one, and [husksec](https://github.com/fernandoirun/husksec) is husk with security tools.

## Who did what

Daniel made the first version of the beauty centre's assistant, with the chat, the closed list of actions and its confirmation, the memory, the permissions and the encryption. I've done the skills, the instructions it has now, the log that shows tampering, the attack tests, the spoken replies and the shield against manipulation, which goes on top of what he had, because his version already treated outside data as information.

The electrical installer is called Maxwell. Daniel designed and built their application, including the engine that turns sketches into diagrams, and I helped with the maintenance quotes, the documentation and the commercial side.

What this guide covers, the decisions and the tests in the example are mine.

## Licence

[MIT](LICENSE).
