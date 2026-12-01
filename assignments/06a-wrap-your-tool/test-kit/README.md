# User test kit: Jung AI copy test

**Status: NOT DONE: needs a person. No session has been run. Nobody has been recruited. There are no testers, quotes or findings in this folder.** This kit is everything a person needs to run the three sessions the brief asks for.

| File | Use |
|---|---|
| `README.md` | Recruiting criteria, consent wording, set-up, the session script and the tasks |
| `observation-sheet.md` | One copy per session. Filled in by the note-taker while the tester works. |
| `results-table.md` | The brief's "fill in the blank" for three testers, and the change log. Empty. |

## 1. Who to recruit

The brief asks for three real users who match the Part 2 user of the Conductor Brief. Not classmates, not family, not the builder.

**Must have (all three testers):**

- Writes, edits or approves brand copy as part of their job, at least monthly: web pages, ads, social posts or emails.
- Works for an organization (or a client) that has some stated brand voice. It does not need to be an archetype.
- Has not seen Jung AI, its documents or this repository.

**Aim for this mix:**

| Tester | Profile | Why |
|---|---|---|
| 1 | Brand manager or marketing manager, in-house | The primary user |
| 2 | Agency copywriter, strategist or creative lead | Checks work before it goes to a client |
| 3 | Content lead on a team that drafts with AI tools | The drift problem the product is built on |

**Good to have across the three:** at least one who has never heard of brand archetypes, and at least one who uses a screen reader, keyboard only, or large text.

**Do not recruit:** anyone on the project, classmates in INFO 7375, or anyone who feels they owe the builder a kind answer.

**If nobody matches:** the brief says to find the closest match, test with them, and write down the gap. Do that. Do not describe a tester as closer to the profile than they are.

A fourth session with a person testing their own LinkedIn About section (the secondary user) is worth running if there is time. It does not replace one of the three.

## 2. Consent wording

Read this aloud, or send it before the session. Ask for a clear "yes" and note the time.

> Thank you for helping. I am testing a tool I built for a course. I am testing the tool, not you. There are no wrong answers.
>
> The session takes about 30 minutes. I will ask you to use the tool and say what you are thinking as you go. I will take written notes. I will not record audio or video unless you say I may.
>
> In my report I will describe your role in general words, such as "brand manager at a mid-sized company". I will not use your name or your employer's name unless you tell me in writing that I may. I may quote something you say, without your name.
>
> Please use only copy that is already public, or that you are allowed to share. Do not paste anything confidential. The tool sends the text you paste to a language model to be read. The tool itself does not save it.
>
> You can stop at any time, and you can ask me to delete my notes.
>
> Do you agree to take part?

Record: date, time, "yes" given (spoken or written), recording allowed (yes or no).

## 3. Set-up (the tester cannot reach the app from their own computer)

The app runs on the builder's computer and answers only on that computer (`127.0.0.1`). There is no public address. That is the owner's decision to make, and it is described in the main README. Until then, use one of these:

- **In person:** the tester sits at the builder's laptop.
- **Remote:** a video call where the builder shares the screen and gives the tester remote control. If remote control is not possible, the tester tells the builder what to click and type. Write down that this happened, because it changes what the test can show.

Before each session:

1. Start the app: `python3 app/server.py` from `assignments/06a-wrap-your-tool`. Open `http://127.0.0.1:5707/`.
2. Check it answers: paste the sample and press Analyze once. Then reload the page so the form is empty.
3. Ask the tester to bring one or two pieces of **public** copy from their own work, 50 to 300 words each. Have a public web page open as a fallback.
4. Have `observation-sheet.md` open in a second window, or printed.
5. Each full analysis makes six or seven model calls. Plan for about five analyses per session.

## 4. The script

**Opening (say only this, as the brief asks):**

> "This is a tool I built. I would like to watch you use it and hear your thinking."

Then: "Please think aloud as you go. I will mostly stay quiet." Do not explain archetypes. Do not explain the fields.

**Task 1: first look (2 minutes).** Do not ask them to do anything yet.

> "Before you click anything: what do you think this is for? What would you expect to get back?"

**Task 2: test a piece of your own copy (8 minutes).**

> "Please use this to check one piece of copy from your own work."

Watch: which "Whose brand?" they choose. What they put in "Name". Whether they choose an intended archetype, and how. What they do during the wait.

**Task 3: read the result (8 minutes).**

> "Tell me what this page is telling you."

Then, only after they have finished talking:

> "In your own words, what does the label mean?"
> "What does the box about 'how steady' mean to you?"
> "If this were a real draft, what would you do next?"

**Task 4: something too short (3 minutes).**

> "Now try it with just a headline or a tagline."

Watch: do they read the message? Do they know what to do next?

**Task 5: free use (5 minutes).**

> "Is there anything else you would want to try?"

**Closing questions (the brief's four):**

1. "What did this help you do?"
2. "What confused you?"
3. "Would you use this again?"
4. "Why, or why not?"

One more, for the positioning work in Part 3:

5. "What would you have used for this before today?"

**Rules for the builder:**

- Do not defend the interface. Listen.
- If they ask "what does this mean?", answer "what do you think it means?" once. If they are stuck for more than a minute, help, and write down that you helped.
- Do not say whether a result is "right".
- Write down what they did, not what you expected them to do.
- Write quotes word for word, or mark them as paraphrase.

## 5. After each session

1. Finish `observation-sheet.md` within the hour, while it is fresh.
2. Copy the summary into `results-table.md`.
3. After all three: list every point of confusion. Mark each one "seen once", "seen twice" or "seen three times". Decide what to change and what to hold, and write the reason for each.
4. Only then revise the one-thing statement in the main README, Part 3B.

## 6. What the sessions are meant to find out

These are open questions, not predictions. Nothing here says what testers will do.

| Question | Why it matters |
|---|---|
| Does a first-time user know what to paste without help? | The brief's test: could the Part 2 user finish a task without the builder in the room? |
| Can they say what Single, Mixed or Confused means in their own words? | Assignment 2 set a target of 4 of 5 first-time users. Never measured. |
| Do they notice the "How steady is this reading?" box, and does it help or put them off? | The one-thing statement rests on showing the spread |
| Do they read the quoted phrases, and do they agree with them? | The other half of the one-thing statement |
| Does "Confused" read as a fact about the writing or as an insult? | The tone rule: truthful and kind |
| Does swapping the name for `[brand]` make sense to them? | A design choice made without user input |
| Do they want the tool to rewrite the copy? | Rewriting is out of scope. If every tester asks for it, the owners should know. |
| What do they use today? | Checks the competitor list against real behavior |
