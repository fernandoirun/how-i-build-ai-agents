**[Leer en español](../es/1-anatomia.md)** · [Guide](../../README.md) · Next: [Skills](2-skills.md)

# 1. How a request works

This page follows one request from the phone to the diary: "Move Cristina to Thursday at five, and write the WhatsApp to let her know." Almost everything that makes an agent trustworthy happens outside the model. The names in this guide are invented.

https://github.com/user-attachments/assets/54afb69f-d9da-4563-99f3-ce93bbec668b

```mermaid
flowchart LR
  A["Person asks"] --> B["Program<br/>who is asking,<br/>what may they see"]
  B --> C["Model<br/>reads and proposes"]
  C --> D["Program<br/>is it on the list,<br/>is it allowed"]
  D --> E{"Person<br/>yes or no"}
  E -->|yes| F["Program does it<br/>and writes it down"]
  E -->|no| G["Nothing happens"]
  F -.-> H["Undo"]
```

In this diagram, only the model is artificial intelligence.

## Step by step

This is how it works in the assistant of [a beauty centre](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.md), version 1.7.

| Step | Who does it | What happens |
|---|---|---|
| 1. The message arrives | Program | Text, voice or a photo. Speech is turned into text on the app's own server. |
| 2. Who is asking | Program | It comes from the open session, never from the message. Typing "I'm the owner" changes nothing. |
| 3. What the model gets | Program | Its instructions, the data this person may see, the last messages, and only the detailed instructions that fit the task ([skills](2-skills.md)). |
| 4. The proposal | **Model** | It answers with a form, not free text: a reply, and a list of actions it would like to take. |
| 5. The check | Program | Is that action on the list? Are the fields right? Does this person have permission? |
| 6. The confirmation card | Program | It writes the summary from the checked data. The model can add a short reason. |
| 7. The decision | **Person** | Yes or no. |
| 8. Doing it | Program | It checks that the slot is free, applies the change, logs who did it, and keeps what it needs to undo it. |

## List of actions

The model in this assistant has no tools, so it can't open files, browse or run anything. It can only fill in a form asking for something to happen.

The form has a closed list with 66 types of action, some of them switched off for now. If something isn't on the list, there is no way to ask for it. Giving someone access, deleting a client for good and sending a WhatsApp aren't on it, so the assistant can't ask for them even if somebody fools it.

These rules are in the program's code, so the model can't skip them. In this video the assistant warns that the new time clashes with another appointment, the person confirms without reading it, and the program refuses anyway:

https://github.com/user-attachments/assets/20920fa3-b780-4b3b-91f2-e2102fcbca2e

## Actions without confirmation

Asking every time is safe, but people who have to confirm forty cards a day stop reading them. So 9 of the 66 types can run without asking, but only if the person turns that on. They are small and easy to undo, like creating a label or an appointment. The app suggests it after several yeses in a row, and a single "no" resets the count.

Moving or cancelling appointments, editing a client's data, and anything to do with money or health always needs confirming. If the model is looking at a photo or a note written by someone else, every action needs confirming, even the ones that were automatic. The reason is in [Security](3-security.md).

## Agents that prepare documents

Other agents take a job and come back with the work done. In [Maxwell](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.md), an electrical installer's technical office, the sketch of an electrical panel goes in and a clean diagram comes out. My business partner, Daniel Alarcón, designed and built that engine, and it is a good example of how to split the work:

| Job | Who |
|---|---|
| Reading a sketch with crossed-out lines and odd handwriting | Model |
| Writing down what it saw, as structured data | Model |
| Checking that data against the electrical rules | Program |
| Drawing the plan (PDF and DXF) | Program |
| Checking that every rating and label in the data is in the drawing | Program |
| Deciding on the uncertain readings, and approving | Person |

https://github.com/user-attachments/assets/04d386de-d31b-4504-8f9e-cb839e2be62e

The model is good at reading the sketch, but it never draws. The program does that part, because the drawing has to come out the same every time.

The check in the fifth row has a limit. It proves that the drawing matches the data, but if the sketch was read wrong, the drawing can pass and still be wrong. That is why a person looks at the uncertain readings one by one. They are sorted into four kinds: the ones that need a decision, the ones that are legible but odd, the ones the model can't read and the ones that are just a note.

## Calculations

A language model can write a wrong total and sound just as sure as with a right one. In Maxwell's quotes the code does the arithmetic, with exact decimals, and if something isn't clear it stops instead of guessing:

- "12.500" could be twelve thousand five hundred or twelve and a half, so the program rejects it.
- A line with a quantity and no price stays "to be priced", and the total is marked as incomplete.
- If a written total does not match quantity by price, it warns you instead of quietly fixing it.

https://github.com/user-attachments/assets/9cf15592-19df-42c2-a9a7-26fd37ce7b48

<sub>In the two Maxwell videos, the screens and the documents come from the real app, on invented data. The AI's part was prepared beforehand, so the videos don't show how long it takes or how often it is right.</sub>

## Parts without AI

The beauty centre's daily summary (for example, "17 appointments, one birthday, a client who is usually late") doesn't use a model. The program counts it from the data, so it's instant and free, and it can't make things up.

Anthropic, the company behind Claude, gives [the same advice](https://www.anthropic.com/engineering/building-effective-agents): start with the simplest thing that works, and add an agent only when it improves the result.

## Failures

Sometimes the model will take too long, the service will go down or the answer won't make sense. We decided what happens then before the first day. The assistant says in plain words that it has failed, and the app keeps working by hand, because nothing depends only on the assistant. Our team can pause the AI without stopping anything else. There is also a daily limit on calls, so that a loop doesn't run up a big bill.

---

Next: [2. Skills](2-skills.md)
