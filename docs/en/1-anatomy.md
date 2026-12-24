**[Leer en español](../es/1-anatomia.md)** · [Guide](../../README.md) · Next: [Skills](2-skills.md)

# 1. What happens when you ask an agent for something

"Move Cristina to Thursday at five, and write the WhatsApp to let her know." One sentence. This page follows it from the phone to the diary, because almost everything that makes an agent trustworthy happens around the model, not inside it. (The names in this guide are invented.)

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

Only one of those boxes is artificial intelligence.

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

## The model has no hands

The model in this assistant has no tools. It cannot open files, browse, or run anything. All it can do is fill in a form asking for something to happen.

And the form has a closed list: 66 types of action, some of them switched off for now. If something is not on the list, there is no way to ask for it. Giving someone access, deleting a client for good or sending a WhatsApp are not on it. **The safest action is the one that does not exist.**

So the rules are not advice to the model. They are code. In this video the assistant warns that the new time clashes with another appointment, the person confirms without reading it, and the program still says no:

https://github.com/user-attachments/assets/20920fa3-b780-4b3b-91f2-e2102fcbca2e

## When it can act alone

Asking every time is safe, and tiring. People who confirm forty cards a day stop reading them.

So 9 of the 66 types can run without asking, if the person turns that on. They are small and easy to undo, like creating a label or an appointment. The app suggests it after several yeses in a row, and a single "no" resets the count. Only the person can turn it on.

Moving or cancelling appointments, editing a client's data, and anything to do with money or health always needs confirming. And if the model is looking at a photo or a note written by someone else, every action needs confirming, even the ones that were automatic. [Security](3-security.md) explains why.

## A second kind of agent: the one that prepares documents

An assistant chats. Other agents take a job and come back with the work done. In [Maxwell](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.md), an electrical installer's technical office, the sketch of an electrical panel goes in and a clean diagram comes out. My business partner, Daniel Alarcón, designed and built that engine, and it is a good example of how to split the work:

| Job | Who |
|---|---|
| Reading a sketch with crossed-out lines and odd handwriting | Model |
| Writing down what it saw, as structured data | Model |
| Checking that data against the electrical rules | Program |
| Drawing the plan (PDF and DXF) | Program |
| Checking that every rating and label in the data is in the drawing | Program |
| Deciding on the uncertain readings, and approving | Person |

https://github.com/user-attachments/assets/04d386de-d31b-4504-8f9e-cb839e2be62e

The model never draws. It reads, which it does well, and the program draws, which has to come out the same every time.

The last row matters most. The check in the fifth row proves that the drawing matches the data. It does not prove that the sketch was read correctly. A drawing can pass it and still be wrong. That is why uncertain readings are shown one by one, sorted by kind: this needs a decision, this is legible but odd, I can't read this, this is just a note.

## Let the program do the sums

A language model writes a wrong total with the same confidence as a right one. So in Maxwell's quotes the code does the arithmetic, with exact decimals, and prefers to stop rather than guess:

- "12.500" could be twelve thousand five hundred or twelve and a half. It is rejected, not guessed.
- A line with a quantity and no price stays "to be priced", and the total is marked as incomplete.
- If a written total does not match quantity by price, it warns. It does not fix it quietly.

https://github.com/user-attachments/assets/9cf15592-19df-42c2-a9a7-26fd37ce7b48

<sub>In the two Maxwell videos, the screens and the documents come from the real app, on invented data. The AI's part was prepared beforehand, so they show how people work with it, not how long it takes or how often it is right.</sub>

## Sometimes the answer is not AI

The beauty centre's daily summary (for example, "17 appointments, one birthday, a client who is usually late") uses no model. It is counted from the data. That makes it instant, free and incapable of making things up.

Anthropic, the company behind Claude, gives [the same advice](https://www.anthropic.com/engineering/building-effective-agents): start with the simplest thing that works, and add an agent only when it improves the result.

## And when it breaks

It will: the model takes too long, the service goes down, the answer makes no sense. Three decisions, made before the first day:

- **It says so**, in plain words.
- **The app keeps working by hand.** The assistant is a shortcut, never the only door.
- **It can be stopped.** Our team can pause the AI without stopping anything else. There is also a daily limit on calls, so a loop cannot turn into a bill.

---

Next: [2. Skills, or how to teach it a job](2-skills.md)
