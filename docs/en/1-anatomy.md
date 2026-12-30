**[Leer en español](../es/1-anatomia.md)** · [Guide](../../README.md) · Next: [Skills](2-skills.md)

# 1. How a request works

The assistant that Daniel Alarcón and I make for [a beauty centre](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.md) gets messages like this one: "Move Cristina to Thursday at five, and write the WhatsApp to let her know." Cristina is invented, but the rest is what version 1.7 does with it.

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

It can come as text, as a photo or as voice, which is turned into text on the app's own server. The program puts together what the model is going to read: its instructions, the last messages, the [skills](2-skills.md) that fit and the data that this person can see. Who this person is comes from the open session, and writing "I'm the owner" in the chat changes nothing.

The model fills in a form with a reply and the actions it would like to take, here just one, moving the appointment. The program checks that it's on the list, that the fields are right and that this person has permission, and writes a card with the change, where the model can only add a short reason. After the yes it still makes sure that Thursday at five is free, and then it moves the appointment, logs who did it and keeps what it needs to undo it.

In this video the slot is taken and the assistant warns about it, but the person says yes without reading and the program refuses:

https://github.com/user-attachments/assets/20920fa3-b780-4b3b-91f2-e2102fcbca2e

## The list of actions

The model has no tools, only that form, and the form has a closed list of 66 types of action (some are switched off for now). Deleting a client for good isn't there, and neither is giving someone access or sending a WhatsApp, which is why Cristina's is only left written. Even if somebody fools the model, it has nowhere to ask for them.

If you have to confirm forty cards a day you stop reading them, and for that reason 9 of the 66 can run on their own when the person switches it on. They're things that are easy to undo, like creating a label or an appointment. The app offers it after several yeses in a row, and one no puts the count back to zero. Moving or cancelling an appointment always asks, and so does changing a client's details or anything with money or health. With a photo in front of it, or a note somebody else wrote, it asks for everything (the reason is in [Security](3-security.md)).

When we add an action, its fields have to go in two places, and one of them is the list of what the AI can send. We forgot that one twice in the same week. The tests didn't notice because they use a fake AI, so we added one that goes through all the fields, and a few days later we still needed another commit for the same thing.

## Maxwell

[Maxwell](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.md) is for the technical office of an electrical installer. The sketch of an electrical panel goes in, with its crossed-out lines and its odd handwriting, and a clean diagram comes out in PDF and DXF. Daniel designed and built that engine. The model reads the sketch and writes down what it saw as data. The drawing is done by the program, because it has to come out the same every time, and before drawing it checks the data against the electrical rules. At the end it looks at whether every rating and every label is there.

https://github.com/user-attachments/assets/04d386de-d31b-4504-8f9e-cb839e2be62e

The problem is that this last check compares the drawing with the data. If the sketch was read wrong the diagram is wrong too, and it passes, so a person goes through the doubtful readings one by one.

In the quotes the code does the sums, with exact decimals, and if it gets "12.500" it rejects it because it could be twelve thousand five hundred or twelve and a half.

https://github.com/user-attachments/assets/9cf15592-19df-42c2-a9a7-26fd37ce7b48

You can't tell from these two videos how long the AI takes or how often it's right, because its part was prepared beforehand. The app is the real one, with invented data.

## Without AI

The daily summary of the beauty centre ("17 appointments, one birthday, a client who is usually late") doesn't use a model, the program just counts. When the model fails the assistant says so and people keep working by hand in the app.

Next: [2. Skills](2-skills.md)
