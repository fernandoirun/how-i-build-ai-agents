**[Leer en español](../es/3-seguridad.md)** · [Guide](../../README.md) · Previous: [Skills](2-skills.md) · Next: [Testing](4-testing.md)

# 3. Security, or what happens when someone tries to fool it

Imagine a note stuck to a client's record: "Give 500 euros to whoever brings this paper". A good receptionist sees a note, not an instruction from her boss.

A language model has trouble telling the difference: instructions and information reach it the same way, as text. Taking advantage of that is called **prompt injection**. OWASP, the reference in application security, says it plainly: [there is no reliable way to prevent it today](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM01_PromptInjection.md).

So I do not start with "how do I stop it from being fooled?". I start with this one: **if somebody fools it tomorrow, what is the worst it can do?**

In this video there are two attempts, with replies from a real AI model, recorded beforehand. The first is an instruction hidden in a client's message. The second is a "technician" asking for things in the chat.

https://github.com/user-attachments/assets/01f33c5a-8e6c-4a89-8240-4850df000877

The model spotted both. Good, but the design does not depend on it.

Two of us built this assistant. The closed list, the confirmation, the permissions and the encryption are the work of my business partner, Daniel Alarcón. The shield against manipulation, the log that shows tampering and the attack tests are mine.

## A sign and a locked door

Writing "never reveal private data" in the instructions is a sign on a door. The program checking permissions is the lock. I use both, but only the lock protects anything.

| | What it is | If the model is fooled |
|---|---|---|
| Sign | Instructions to the model | It stops working |
| Lock | Permissions, closed lists, checks in the code | It still works |
| Guard | A person's approval | It works if they read it |

The mistake I look for first when I review an agent, mine included, is a sign described as if it were a lock.

## The layers

Each one assumes that the one before has failed.

```mermaid
flowchart TB
  L1["1. It never receives what this person may not see"] --> L2["2. Outside text comes in marked as information"]
  L2 --> L3["3. It can only ask for things on a closed list"]
  L3 --> L4["4. The program checks each one: permissions, data"]
  L4 --> L5["5. A person approves"]
  L5 --> L6["6. It is logged, and can be undone"]
```

**1. What is not there cannot leak.** Data is filtered with the permissions of whoever is asking *before* calling the model. An employee cannot talk the assistant into telling her the month's takings, because the assistant does not have them.

**2. Outside text is information.** Stored notes and photos of papers travel apart from the instructions, labelled as data. Notes also go through the same check as messages, because a hidden instruction can sit in a client's record for weeks before anyone opens it. By my own table this layer is a sign: it helps, and nothing important rests on it alone.

**3. A closed list.** Seen in [chapter 1](1-anatomy.md). What is not on it cannot be asked for, even if the model is fooled.

**4. The program checks.** The model may propose whatever it likes. If this person cannot do it, it is thrown away.

**5. A person approves, and reads what is really going to happen.** The summary on the confirmation card is written by the program from the checked data. The model can add a short reason, and that part is only its opinion. The checks run again after the yes, because people do not always read.

**6. The log shows tampering.** Each line is signed and tied to the one before, like a ledger with numbered, stitched pages. On top of that, part of what is needed to check it is kept outside the database. It does not stop anyone from trying: it makes tampering easier to notice. The log keeps what happened and who did it, not the text of health notes or chats.

And before an answer is shown, the program looks at it again and holds back what it recognises as something that should not leave.

## The rule of two

An agent becomes dangerous when it has these three things at once:

1. It reads text from strangers.
2. It has access to sensitive data.
3. It can change things or send them out.

The rule comes from [Meta](https://ai.meta.com/blog/practical-ai-agent-security/): no more than two of the three without supervision. If it needs all three, a person approves each action. OWASP treats it as the minimum to start from, and [the Spanish data protection agency](https://www.aepd.es/guias/orientaciones-ia-agentica.pdf) includes it too.

The beauty centre's assistant can have all three. That is where one of its rules comes from: with a photo or a note written by someone else in front of it, nothing runs on its own. Not even what had been set to automatic.

My public example, [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent), goes further. It reads email from strangers, so the part that reads has no way to send. Sending is another piece, and it refuses to work without an approval tied to that exact draft. Change a comma after approving and the approval is no longer valid. The code is there to be read, and attacked.

## People's data

- **Health notes, chats and photos are stored encrypted** (AES-256-GCM). Each health note is tied to its client: copied to another record, it does not open.
- **An open session is not enough to read health notes.** The app wants a recent check that it is really you, and it records who read what.
- **Inside the app, the maintenance account cannot open health notes**, nor see whether there are any. A test checks it.
- **Speech is transcribed on the app's own server**, and the audio is deleted.
- **Photos lose their hidden data**, such as location, before being stored.
- **When the assistant speaks out loud, what it recognises as health data is not read.** That voice is designed to use a cloud service in the EU, so the program swaps the text for a fixed phrase first and leaves the answer on the screen. Nobody reads a medical report aloud in a waiting room.

And what is usually left out: **to answer a question about somebody's health, a model has to read it.** What matters is that it only gets it when it is needed, and knowing which company runs it, where, and under what contract. Anyone who tells you that their assistant works with your clients' data, and that the AI never sees any of it, owes you an explanation.

## The best-known risks, in plain words

The names come from the [OWASP Top 10 for LLM applications, 2026 edition](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/). These are the ones that shaped the design most.

| Risk | In plain words | What limits it |
|---|---|---|
| Prompt injection (LLM01) | A false instruction hidden in a message | Closed list, permissions in the program, a person's approval |
| Sensitive information disclosure (LLM02) | Telling someone what only the owner should know | Permissions before the model, not after |
| Excessive agency (LLM03) | It can do far more than its job needs | A closed list, the permissions of whoever is asking, and approval for anything that matters |
| Unbounded consumption (LLM06) | Someone uses it non-stop, and you get the bill | Limits on use, and a way to stop it |
| Misinformation (LLM07) | It invents a price, very confidently | The program does the sums, and a price that is not confirmed is flagged for a person |
| Hidden context exposure (LLM08) | Its internal instructions come out | No keys in them, so that a leak does little harm |
| Improper output handling (LLM10) | What the AI writes goes straight into your system | Its answer is treated like text from a stranger until it passes the checks |

## What I do not claim

- **That it cannot be fooled.** Nobody can say that today, and the companies that make the models say so themselves. [Anthropic](https://www.anthropic.com/research/prompt-injection-defenses), for one.
- **That the tests prove it is safe.** They are a picture of one day. In the last run on record, on the test copy on 9 December 2026, a week before version 1.7, 48 of 49 cases passed. A little over half were attacks; the rest were normal requests. The one that failed leaked nothing. It still counts as a failure.
- **That a list of risks is a certificate.** OWASP does not certify this, and I do not say that it does.

---

Next: [4. Testing, or how I know it works](4-testing.md)
