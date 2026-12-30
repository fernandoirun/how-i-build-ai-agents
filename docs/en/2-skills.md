**[Leer en español](../es/2-habilidades.md)** · [Guide](../../README.md) · Previous: [How a request works](1-anatomy.md) · Next: [Security](3-security.md)

# 2. Skills

A skill is like a recipe card for an AI agent. It says when to use it, the steps, what it should never do and how to tell it came out right, and the agent only opens the one it needs. In practice it is [a folder with a `SKILL.md` file](https://agentskills.io/specification): a header that says what it is for, and the instructions below.

```
quote-draft/
├── SKILL.md              when to use it, the steps, the rules
└── references/
    └── price-list.md     only opened when it is needed
```

There is a complete one in this repository: [`example/quote-draft`](../../example/quote-draft/SKILL.md). The company is invented, but the skill works.

## Prompt size

Everything a model has to read competes for its attention, and you pay for it in every message. That is why I don't use one long prompt.

In the beauty centre's assistant, measured in the copy where we try changes:

| What the model reads | Characters |
|---|---|
| The core: role, limits, and a one-line entry per skill | about 20,000 |
| The same with all 32 skills open at once | about 122,000 |

The model always sees the list of titles and only opens the skills the task needs.

```mermaid
flowchart LR
  M["Message"] --> P{"Does the program<br/>see which job it is?"}
  P -->|yes| L["Load that skill<br/>and its companions"]
  P -->|no| C["Model sees<br/>only the titles"]
  C -->|"I need this one"| L
  C --> R["Answer"]
  L --> R
```

If the model asks for a skill it doesn't have, the program asks it again with that skill loaded, but only once per message, so that it can't go round in circles. The owner's skills aren't offered to anyone else, even if the model asks for them.

## How I write one

- The description says when to use the skill and when not to. It is the only part that is always read, so it decides whether the skill gets used. The example ends with "Not for invoices, complaints or appointments".
- I think about who will receive the result. The example starts with the manager who reads the quote on a phone, between calls. Many of the rules come from there, for example that a doubt always has to be shown.
- I write the reason next to each rule. "Do not give a partial total" is easy to break. "Do not give a partial total: it gets read as the price" also covers the cases I did not think of.
- Each skill does one job. If it needs another one, it says so and they are loaded together. The one for missed appointments brings the diary with it.
- Security goes outside the skills, most of it in the code. Sometimes a skill doesn't get loaded, and what protects the data always has to be there.
- Each skill needs an exam, with at least one everyday request that has to trigger it and some similar ones that must not. In the beauty centre's newest skills, a test checks that the first kind is there. Two of my own still don't have theirs. There is more about this in [Testing](4-testing.md).

## Mistakes

Three real mistakes that ended up as a rule with its own test:

- When we tested with the real model, a sentence about staff holidays did not load the staff skill. We widened its trigger and turned that sentence into a permanent test.
- In one of Legium's own sales texts, a service that had not been delivered slipped in. Since then every claim is checked against its source before it goes out.
- The example in this repository raised a warning and did not explain it, and because of that it lost an exam to a short prompt. The numbers are in [chapter 4](4-testing.md).

## Skills I use myself

I also use skills in my own work. One makes the agent check the facts and think about who will receive the result before it starts. Another closes each job with next steps that are worth doing, and one of its tests checks that it stays quiet after a quick question. There is one that documents what we set up, and one that keeps folders in order: it starts with an inventory, shows me the plan, and moves nothing until I say yes.

## Skills from other people

Your agent will follow whatever a skill says, so installing one from someone you don't know is like running their program. [Anthropic recommends](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) using only skills from sources you trust. Read all of it before you install it, including the attached files.

---

Next: [3. Security](3-security.md)
