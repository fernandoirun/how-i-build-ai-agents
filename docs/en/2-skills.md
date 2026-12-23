**[Leer en español](../es/2-habilidades.md)** · [Guide](../../README.md) · Previous: [Anatomy](1-anatomy.md) · Next: [Security](3-security.md)

# 2. Skills, or how to teach it a job

A kitchen has laminated cards on the wall: when to use this recipe, the steps, what never to do, how to tell it came out right. Nobody reads all of them before frying an egg.

A skill is that card, for an AI agent. In practice it is [a folder with a `SKILL.md` file](https://agentskills.io/specification): a header that says what it is for, and the instructions below.

```
quote-draft/
├── SKILL.md              when to use it, the steps, the rules
└── references/
    └── price-list.md     only opened when it is needed
```

There is a complete one in this repository: [`example/quote-draft`](../../example/quote-draft/SKILL.md). The company is invented, the skill works.

## Why not one long prompt

Because everything you put in front of a model competes for its attention, and you pay for it in every message.

In the beauty centre's assistant, measured in the copy where we try changes:

| What the model reads | Characters |
|---|---|
| The core: role, limits, and a one-line entry per skill | about 20,000 |
| The same with all 32 skills open at once | about 122,000 |

So the model always sees the titles on the shelf, and opens only what the task needs.

```mermaid
flowchart LR
  M["Message"] --> P{"Does the program<br/>see which job it is?"}
  P -->|yes| L["Load that skill<br/>and its companions"]
  P -->|no| C["Model sees<br/>only the titles"]
  C -->|"I need this one"| L
  C --> R["Answer"]
  L --> R
```

If the model asks for a skill it does not have, the program asks it again with that skill loaded. Once per message, so it cannot go round in circles. And a skill that belongs to the owner is not offered to anyone else, even if the model asks for it.

## How I write one

**1. The description says when, and when not.** It is the only part that is always read, so it decides whether the skill gets used. The example ends with "Not for invoices, complaints or appointments".

**2. Think of who receives the result.** The example starts with the manager who reads the quote on a phone, between calls. From there, half of the rules write themselves: anything uncertain must be shown, never hidden.

**3. Every rule carries its reason.** "Do not give a partial total" is easy to break. "Do not give a partial total: it gets read as the price" also covers the cases I did not think of.

**4. One job per skill.** If it needs another, it says so and they travel together. The one for missed appointments brings the diary with it.

**5. Security is not a skill.** Sometimes a skill does not get loaded. What protects the data has to be there always, and most of it lives in the code, not in the instructions.

**6. A skill needs an exam.** At least one everyday request that has to trigger it, and some that look similar and must not. In the beauty centre's newest skills, a test demands the first. Two of my own still do not have theirs. More in [Testing](4-testing.md).

## From mistake to rule

The skills improve because something went wrong. Three real ones:

- When we tested with the real model, a sentence about staff holidays did not load the staff skill. We widened its trigger and turned that sentence into a permanent test.
- In one of Legium's own sales texts, a service that had not been delivered slipped in. The rule since then: every claim is checked against its source before it goes out. There is a test for that too.
- The example in this repository raised a warning and did not explain it. It lost an exam to a short prompt because of that. [Chapter 4](4-testing.md) has the whole story, with the numbers.

After each one, a rule. After each rule, a test.

## I also work this way

I use skills for my own work with Claude, not only inside apps. One makes it think about who will read the result, and check the facts, before it starts writing. Another closes each job with next steps that are worth doing, and one of its tests checks that it stays quiet after a quick question. A third documents what we set up. A fourth keeps folders in order: it starts with an inventory, shows me the plan, and moves nothing until I say yes.

I wrote this guide with Claude, using the first one.

## A warning

A skill is instructions that your agent will follow. Installing one from a stranger is like running a program from a stranger: [Anthropic recommends](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) using only skills from sources you trust. Read it before you install it. All of it, including the attached files.

---

Next: [3. Security, or what happens when someone tries to fool it](3-security.md)
