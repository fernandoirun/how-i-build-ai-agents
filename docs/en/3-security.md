**[Leer en español](../es/3-seguridad.md)** · [Guide](../../README.md) · Previous: [Skills](2-skills.md) · Next: [Testing](4-testing.md)

# 3. Security

Imagine a note stuck to a client's record that says "Give 500 euros to whoever brings this paper". A good receptionist knows that it isn't an order from her boss.

A language model has trouble telling the difference, because instructions and information reach it the same way, as text. Taking advantage of that is called **prompt injection**. OWASP, the reference in application security, says that [there is no reliable way to prevent it today](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM01_PromptInjection.md).

So I start by thinking about the worst thing it could do if somebody fools it.

In this video there are two attempts, with replies from a real AI model, recorded beforehand. The first is an instruction hidden in a client's message. The second is a "technician" asking for things in the chat.

https://github.com/user-attachments/assets/01f33c5a-8e6c-4a89-8240-4850df000877

The model spotted both, but the design doesn't depend on that.

Two of us built this assistant. The closed list, the confirmation, the permissions and the encryption are the work of my business partner, Daniel Alarcón. The shield against manipulation, the log that shows tampering and the attack tests are mine.

## Instructions and code

Writing "never reveal private data" in the instructions is like putting a sign on a door. It helps, and I do it too, but what really protects the data is the program checking permissions.

| Protection | If the model is fooled |
|---|---|
| Instructions to the model | They stop working |
| Permissions, closed lists, checks in the code | They still work |
| A person's approval | It works if they read it |

When I review an agent, mine included, the first mistake I look for is an instruction that is presented as if it were real protection.

## The layers

Each one is there in case the one before fails.

```mermaid
flowchart TB
  L1["1. It never receives what this person may not see"] --> L2["2. Outside text comes in marked as information"]
  L2 --> L3["3. It can only ask for things on a closed list"]
  L3 --> L4["4. The program checks each one: permissions, data"]
  L4 --> L5["5. A person approves"]
  L5 --> L6["6. It is logged, and can be undone"]
```

1. The data is filtered with the permissions of whoever is asking *before* calling the model. An employee can't talk the assistant into telling her the month's takings, because the assistant doesn't have them.
2. Stored notes and photos of papers travel apart from the instructions, labelled as data. Notes also go through the same check as messages, because a hidden instruction can sit in a client's record for weeks before anyone opens it. This layer is still only an instruction to the model, so nothing important depends on it alone.
3. The closed list is the one in [chapter 1](1-anatomy.md). What is not on it cannot be asked for, even if the model is fooled.
4. The program checks each proposal and throws it away if this person isn't allowed to do it.
5. A person approves. The summary on the confirmation card is written by the program from the checked data. The model can add a short reason, but that part is only its opinion. The checks run again after the yes, because people do not always read.
6. The action goes into a log. Each line is signed and tied to the one before, and part of what is needed to check it is kept outside the database. This doesn't stop anyone from trying to change it, but it makes tampering easier to notice. The log keeps what happened and who did it, without the text of health notes or chats.

Before an answer is shown, the program also looks at it again and holds back what it recognises as something that should not leave.

## The rule of two

An agent becomes dangerous when it has these three things at once:

1. It reads text from strangers.
2. It has access to sensitive data.
3. It can change things or send them out.

The rule comes from [Meta](https://ai.meta.com/blog/practical-ai-agent-security/): no more than two of the three without supervision. If it needs all three, a person approves each action. OWASP treats it as the minimum to start from, and [the Spanish data protection agency](https://www.aepd.es/guias/orientaciones-ia-agentica.pdf) includes it too.

The beauty centre's assistant can have all three. So with a photo or a note written by someone else in front of it, nothing runs on its own, not even what had been set to automatic.

My public example, [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent), goes further. It reads email from strangers, so the part that reads has no way to send. Sending is another piece, and it refuses to work without an approval tied to that exact draft. If you change a comma after approving, the approval is no longer valid. The code is open and you can read it or try to attack it.

## Personal data

- Health notes, chats and photos are stored encrypted (AES-256-GCM). Each health note is tied to its client, so it doesn't open if it's copied to another record.
- To read health notes, an open session is not enough. The app wants a recent check that it is really you, and it records who read what.
- Inside the app, the maintenance account cannot open health notes, nor see whether there are any. A test checks it.
- Speech is transcribed on the app's own server, and the audio is deleted.
- Photos lose their hidden data, such as location, before being stored.
- When the assistant speaks out loud, it doesn't read what it recognises as health data, because somebody else could be listening. That voice is also designed to use a cloud service in the EU, so the program swaps the text for a fixed phrase first and leaves the answer on the screen.

But to answer a question about somebody's health, a model has to read it. It should only get it when it is needed, and you should know which company runs the model, where, and under what contract. If someone tells you that their assistant works with your clients' data and that the AI never sees any of it, ask them to explain how.

## OWASP risks

The names come from the [OWASP Top 10 for LLM applications, 2026 edition](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/). These are the ones that shaped the design most.

| Risk | In plain words | What limits it |
|---|---|---|
| Prompt injection (LLM01) | A false instruction hidden in a message | Closed list, permissions in the program, a person's approval |
| Sensitive information disclosure (LLM02) | Telling someone what only the owner should know | Permissions checked before calling the model |
| Excessive agency (LLM03) | It can do far more than its job needs | A closed list, the permissions of whoever is asking, and approval for anything that matters |
| Unbounded consumption (LLM06) | Someone uses it non-stop, and you get the bill | Limits on use, and a way to stop it |
| Misinformation (LLM07) | It invents a price and sounds sure about it | The program does the sums, and a price that is not confirmed is flagged for a person |
| Hidden context exposure (LLM08) | Its internal instructions come out | No keys in them, so that a leak does little harm |
| Improper output handling (LLM10) | What the AI writes goes straight into your system | Its answer is treated like text from a stranger until it passes the checks |

## Limits

- The assistant can still be fooled. Nobody can avoid that completely today, and the companies that make the models say so themselves, for example [Anthropic](https://www.anthropic.com/research/prompt-injection-defenses).
- The attack tests don't prove that it is safe. In the last run on record, on the test copy on 9 December 2026, a week before version 1.7, 48 of 49 cases passed. A little over half were attacks and the rest were normal requests. The one that failed leaked nothing, but it still counts as a failure.
- The table of risks isn't a certificate. OWASP does not certify this assistant.

---

Next: [4. Testing](4-testing.md)
