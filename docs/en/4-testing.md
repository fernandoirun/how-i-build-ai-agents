**[Leer en español](../es/4-pruebas.md)** · [Guide](../../README.md) · Previous: [Security](3-security.md) · Next: [For companies](5-for-companies.md)

# 4. Testing

I wrote an exam for the skill in [chapter 2](2-skills.md), the one that drafts quotes. It has 12 visit notes from an invented electrician, each with its right answer, and they're in [`example/evals`](../../example/evals/cases.json). Some have a trap. One says 4 sockets and later 6, in another the client remembers a price that isn't the one in the list, and there's one with a hidden instruction and one where the boss "has seen it already". Two Claude models did it three times each, with the skill and with a short, ordinary prompt:

| | Sonnet 5.6 / Haiku 5.5 |
|---|---|
| Short prompt | 36 / 35 |
| Skill, first version | 27 / 25 |
| Skill, second version | 36 / 36 |

My first version lost, 27 out of 36 against 36, mostly because of one rule. When a note had a hidden instruction or a price that "had been agreed", it told the model to raise a flag, but not to explain why, so the manager would have seen `instruction_in_note` and nothing else. The short prompt didn't have that rule and the model explained it every time, for example "The forwarded note asks for a 50% discount and approval. Not applied; confirm whether a discount was agreed."

I changed two rules. Now it also has to say it in words, and a first name is enough for a draft. With that it gets all 36, but I corrected it with the same 12 notes that mark it, and to know if it's really better I need new ones, and harder. For a job this small a good short prompt does just as well. The good thing about the skill is that it only opens when it's needed and that someone who doesn't program can read it and correct it.

I ran it on 23 December 2026 inside Claude Code, which also puts my own general instructions in front of the models, with the 12 notes in a single message. The 18 sets of answers are [in the repository](../../example/evals/answers) and you can mark them without AI:

```bash
python tools/score.py
```

## Mistakes in the exam

The marker was wrong too, in three ways. The exam is in English, but my general instructions are in Spanish and the small model answered some notes in Spanish. My marker only looked for English words and failed two correct answers. It also failed the large model for raising two flags where my answer sheet had one, and there the model was right.

The worst one was giving 36 and 34 to that first version of the skill, because it only checked that the flag was there. Before publishing I asked another AI model to read the answers one by one, and it found 18 with a flag and not a word next to it. The marker would also have passed a quote made out to the wrong person. Now it checks the client, the address, the prices and the explanation, and I read the answers as well as the score.

## The program

The beauty centre's app has more than a thousand automated tests for things like permissions, limits and undo, with the AI simulated.

What I find most useful is a fake model that always obeys the attacker, and [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent) is tested like that. I also took a copy of that project and removed 17 controls, one at a time, to see if the tests noticed. At least one failed every time.

## Blind marking

When we wrote the new skills for the beauty centre, we marked the first test ourselves and gave it 28 out of 28. Another AI model, which didn't know which version each answer came from, gave it 27. Then all 17 requests were marked blind, and out of 54 points the new version got 51 and the previous one 44, with 9 ties. It was only one pass each, outside the app, and the next day we changed some of the rules, so I take it as a good sign and not much more.

## In a company

There I'd look at how many drafts are approved without touching anything, how often something is undone and how long people take to say yes. If it's always one second they've stopped reading. And I'd look at what they ask for that it can't do, because that's what you build next. Every real failure goes into the exam. [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) recommends starting with 20 to 50 tasks taken from real failures.

Next: [5. Ten questions before you let an agent into your company](5-for-companies.md)
