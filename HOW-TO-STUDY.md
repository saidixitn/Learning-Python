# How to Study

This page describes the daily routine the course is designed around, how to use the website, and what to do when you are stuck.

---

## Daily Routine (about 3 hours)

Each day has two pages: the **lesson** (notes and examples) and the **practice** (exercises and a project). Follow these steps in order.

| Step | What to do | Where | Time |
|---|---|---|---|
| 1. Recall | Answer the recall questions from earlier days, then open the answers and check | Top of the lesson, under **Recall** | 10 min |
| 2. Lesson | Read each section. Type every example into a file in `my-code/` and run it. Predict the output before you run it. | The lesson | 60 min |
| 3. Practice | Complete the eight exercises without looking anything up first | The practice page, Levels 1 to 3 | 60 min |
| 4. Project | Build the project | End of the practice page | 35 min |
| 5. Self-check and save | Answer the five self-check questions, then commit and push your code ([SETUP.md](SETUP.md), step 9) | End of the lesson, under **Self-Check** | 15 min |

Day 1 has no recall questions; start at step 2.

**Pass mark:** 4 out of 5 on the self-check. If you pass, select **Mark day complete** on the website. If not, reread the sections for the questions you missed the next morning, try the self-check again, then continue.

You do not have to finish a day in one sitting. You can stop at the end of any section.

---

## Using the Website

- **Run:** every example has a **Run** button that runs it in your browser. Use it to check the output, then type the example yourself in VS Code. Running code you did not type is not practice.
- **Playground:** an empty editor for quick experiments, such as "what does `7 // 2` give?"
- **Glossary:** every term in the course, with a short meaning and a link to the lesson that teaches it.
- **Progress:** **Mark day complete** saves your progress in this browser. With a free account (**Sign in**, then **Create account**), it is saved to your account and works on any device. You also appear on the **People board**, which shows where each learner is.

---

## When You Are Stuck

Getting stuck is a normal part of programming, at every level of experience. Work through these steps in order.

1. **Read the error from the bottom up.** The last line gives the error type and cause, for example `NameError: name 'totl' is not defined`. The lines above show which line failed.
2. **Check the lesson's Common Errors table.** It lists the usual errors for that day, with the fix.
3. **Compare your code with the example, character by character.** Look for a missing colon, bracket or quote, wrong indentation, or a misspelled name.
4. **Print the values.** Add `print()` lines just before the line that fails, to see what each variable holds. Day 7 teaches this.
5. **Look up unfamiliar words** in the [Glossary](GLOSSARY.md).
6. **Use the 20-minute rule.** Work alone for 20 minutes, then open one hint. After 10 more minutes, open the next hint.
7. **Ask for a hint, not the answer.** Send your code and the full error to Claude (see below) and ask for one hint.
8. **Move on and come back.** If an exercise still fails after about an hour, go to the next one and return to it tomorrow.

---

## Study Rules

1. **Type the code; do not copy and paste.** Typing makes you notice every colon, bracket and quote.
2. **Predict before you run.** State the output you expect. A wrong prediction shows exactly which part you have not yet understood.
3. **Make errors on purpose.** Remove a bracket or misspell a name, run the code, and read the message, so that you recognise it when it appears in your own code.
4. **Explain your code aloud.** If you cannot explain what a line does and why, you do not understand it yet.
5. **Do not skip two days in a row.** On a busy day, study for 30 minutes. Regular short sessions are more effective than occasional long ones.

---

## Common Mistakes and Corrections

| Mistake | Correction |
|---|---|
| Reading notes without typing the examples | Type and run every example. |
| Asking an AI tool to write the code | Ask for a hint or an explanation, not the full solution. |
| Treating error messages as failure | An error message states what went wrong and where. Read it before changing the code. |
| Restarting from Day 1 when confused | Repeat only the day or section that is unclear. |
| Judging your ability by early speed | Early progress is slow for everyone. Speed comes from practice. |
| Stopping during Days 8–14 (functions and classes) | These topics take longer to absorb. Continue: later days use them constantly, which reinforces them. |
| Moving to AI libraries too early | NumPy and pandas are easier once lists, loops and dictionaries are solid. |
| Starting a large project too soon | A small program that works teaches more than a large one that does not. |
| Comparing your progress with others | Compare with your own progress last week. The People board is not a race. |
| Studying at random times | Study at the same time and place each day. |

---

## Working with Claude as Your Tutor

Claude is an AI assistant (claude.ai). Use it as a tutor that explains ideas and gives hints. Start your message with one of these:

| You send | Claude responds with |
|---|---|
| `Day 4` | An explanation of Day 4 and answers to your questions |
| `Day 4 review` followed by your code | A code review: errors, improvements and habits to change. No complete solutions. |
| `Hint for Day 4 exercise 6` | One hint |
| `Explain this error:` followed by the error | What the error means and where to look |
| `Quiz me on Days 1–4` | A recall quiz on earlier topics |
| `Explain Day 4 loops differently` | A second explanation using a different approach |

If you see a full solution, do not copy it. Close it, wait ten minutes, and write your own version.

---

## When Progress Feels Slow

- Confusion is expected when a topic is new. It usually clears once you have written a few programs that use the idea.
- Take a five-minute break. A problem is often easier to see after a pause.
- Review your commits on GitHub, or the days marked complete on the website, to see what you have already covered.
- If a whole topic is unclear, repeat that day's lesson and self-check rather than moving on.

Next: [Day 1](week-1-basics/day-01-hello-python/lesson.md)
