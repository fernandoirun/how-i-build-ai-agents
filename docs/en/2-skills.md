**[Leer en español](../es/2-habilidades.md)** · [Guide](../../README.md) · Previous: [How a request works](1-anatomy.md) · Next: [Security](3-security.md)

# 2. Skills

You pay for everything a model reads, and you pay for it again in every message. In our test copy the beauty centre's assistant has 32 skills, and with all of them open it would be about 122,000 characters each time. What it always reads is about 20,000, with its role, its limits and one line for each skill, and from there it opens the one it needs.

A skill is [a folder with a `SKILL.md`](https://agentskills.io/specification) that explains one job, with when to use it, the steps and what it must never do. This one is complete in [`example/quote-draft`](../../example/quote-draft/SKILL.md), for a company that doesn't exist:

```
quote-draft/
├── SKILL.md              when to use it, the steps, the rules
└── references/
    └── price-list.md     only opened when it is needed
```

If the program can see from the message which job it is, it loads the skill. If it can't, the model sees the titles and asks for one:

```mermaid
flowchart LR
  M["Message"] --> P{"Does the program<br/>see which job it is?"}
  P -->|yes| L["Load that skill<br/>and its companions"]
  P -->|no| C["Model sees<br/>only the titles"]
  C -->|"I need this one"| L
  C --> R["Answer"]
  L --> R
```

Then the program asks it again with that skill loaded, once per message at most so it doesn't go round in circles. The owner's skills aren't offered to anybody else, even if the model asks for them.

The annoying part is when the right thing doesn't get loaded. In a demo I asked the assistant to take me to a screen, and the button didn't even show up. It only got the map of the app if the sentence sounded like a question, like "where is…?", and with "take me to…" it got nothing. We changed that. A sentence about staff holidays didn't load the staff skill either, and that sentence is now one of the tests.

## How I write one

The description is what matters most, because it's the only part that's always read. I write when to use the skill and also when not to, and the one in the example ends with "Not for invoices, complaints or appointments".

Then I think about who's going to read the result. In the example it's an office manager who opens the quote on her phone, between two calls, and that's where the rule that a doubt always has to be shown comes from. I also write down why each rule is there. "Do not give a partial total" is easy to break on its own, but if it says that a partial total gets read as the price, it works for cases I hadn't thought of.

Permissions don't go in a skill, they go in the code, because some day the skill won't load. Every skill should have its own exam too, like the one in [Testing](4-testing.md), but two of mine still don't.

## The ones I use

I have a few for my own work. One keeps folders in order, and before moving anything it makes an inventory, shows me the plan and waits for my yes. Another one ends each job with next steps, and it has a test to check that it keeps quiet after a quick question.

If you install somebody else's, read all of it first, with the attached files, because your agent is going to do what it says. [Anthropic recommends](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) using only the ones from sources you trust.

Next: [3. Security](3-security.md)
