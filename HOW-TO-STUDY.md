# How to Study

Most people who start learning to program stop within the first two weeks. The usual reason is not ability; it is the method. This page describes a method that works: what to do each day, and what to do when you are stuck.

---

## Daily Routine (about 3 hours)

Each day has two pages: the **lesson** (notes and examples) and the **practice** (exercises and a project). Work through them in this order.

| Step | What to do | Where | Time |
|---|---|---|---|
| 1. Recall | Answer the recall questions from earlier days, then open the answers and check | Top of the lesson, under **Recall** | 10 min |
| 2. Lesson | Read each section. Type every example into a file in `my-code/` and run it. Predict the output before you run it. | The lesson | 60 min |
| 3. Practice | Complete the eight exercises without looking anything up first | The practice page, Levels 1 to 3 | 60 min |
| 4. Project | Build the project | End of the practice page | 35 min |
| 5. Self-check and save | Answer the five self-check questions, then commit and push your code ([SETUP.md](SETUP.md), step 9) | End of the lesson, under **Self-Check** | 15 min |

Day 1 has no recall questions; start at step 2.

**Pass mark:** 4 out of 5 on the self-check. If you score 4 or 5, the day is complete: select **Mark day complete** on the website. If you score lower, reread the sections behind the questions you missed the next morning, answer the self-check again, then continue.

You do not have to finish a day in one sitting. Stop at the end of any section and continue the next day.

---

## Using the Website

- **Run buttons:** every example in a lesson has a **Run** button that runs the code in your browser. Use it to check what an example prints. Then type the example yourself in VS Code; running someone else's code is not practice.
- **Playground:** an empty editor in the browser for quick experiments, such as "what does `7 // 2` give?"
- **Glossary:** every technical term in the course, with a plain definition and a link to the lesson that teaches it.
- **Progress:** **Mark day complete** at the end of each day records your progress. Without an account it is saved in that browser only. With a free account (**Sign in**, then **Create account**) it is saved to your account, so it follows you to any device, and you appear on the **People board**, which shows where each learner is in the course.

---

## When You Are Stuck

Being stuck is a normal part of programming, not a sign that you are doing badly. Work through these steps in order.

1. **Read the error message from the last line upward.** The last line states the error type and the cause, for example `NameError: name 'totl' is not defined`. The lines above it show which line of your file failed.
2. **Check the lesson's Common Errors table.** Each lesson lists the errors beginners usually meet that day, with the cause and the fix.
3. **Compare your code with the example, character by character.** Most early errors are a missing colon, bracket or quote, wrong indentation, or a misspelled name.
4. **Print the values.** Add `print()` lines to show what each variable holds just before the line that fails. Day 7 teaches this method in detail.
5. **Look up unfamiliar words** in the [Glossary](GLOSSARY.md), and reread the section of the lesson that introduces them.
6. **Apply the 20-minute rule.** Work on the problem alone for 20 minutes. Then open one hint. If you are still stuck after another 10 minutes, open the next hint.
7. **Ask for a hint, not the answer.** Send your code and the full error message to Claude (see below) and ask for one hint.
8. **Move on and come back.** If an exercise still does not work after about an hour in total, note it, continue with the next one, and return to it the next day. A rested mind often sees the problem at once.

---

## Study Rules

1. **Type the code; never copy and paste.** Typing forces you to notice every colon, bracket and quote, which is where most early errors occur.
2. **Predict before you run.** Before running any code, state what you expect it to output. When your prediction is wrong, you have found exactly what you need to learn.
3. **Cause errors deliberately.** Remove a bracket or misspell a name, run the code, and read the message. You will then recognise that error immediately when it occurs naturally.
4. **Explain your code aloud.** If you cannot explain what a line does and why, you do not yet understand it.
5. **Never skip two days in a row.** On a difficult day, study for 30 minutes. Consistency matters more than the length of any single session.

---

## Common Mistakes and Corrections

| Mistake | Correction |
|---|---|
| Reading notes without typing the examples | Reading is not practice. Type and run every example. |
| Asking an AI tool to write the code | Ask for a hint or an explanation of a concept, never the complete solution. |
| Treating error messages as failure | An error message is a precise report of what went wrong and where. Read it. |
| Restarting from Day 1 when confused | Never restart. Repeat only the specific day or section that is unclear. |
| Assuming slow progress means lack of ability | Speed comes from repetition, not talent. Everyone is slow at first. |
| Stopping during Days 8–14 (functions and classes) | These topics are difficult for everyone. Persist; later topics build on them and become easier. |
| Moving to AI libraries too early | NumPy and pandas are straightforward only when lists, loops and dictionaries are solid. |
| Starting a large project too soon | Small programs that work teach more than large programs that do not. |
| Comparing your progress with others online | Compare only with your own progress from the previous week. Use the People board for motivation, not as a race. |
| Studying at random times | Use the same time and place each day until it becomes routine. |

---

## Working with Claude as Your Tutor

Claude is an AI assistant (claude.ai). Use it as a tutor that explains and gives hints. Start a message with one of these phrases:

| You send | Claude responds with |
|---|---|
| `Day 4` | An explanation of Day 4 and answers to your questions |
| `Day 4 review` followed by your code | A code review: errors, improvements and habits to change. No complete solutions. |
| `Hint for Day 4 exercise 6` | One hint |
| `Explain this error:` followed by the error | What the error means and where to look |
| `Quiz me on Days 1–4` | A recall quiz on earlier topics |
| `Explain Day 4 loops differently` | A second explanation using a different approach |

If Claude gives you a complete solution, do not copy it. Close it, wait ten minutes, and write the solution yourself from memory.

---

## When Progress Feels Slow

- Confusion is a normal part of learning something new. It shows that you are working at the edge of your current knowledge.
- Step away for five minutes. Solutions often become clear after a short break.
- Look at your commit history on GitHub, or the days you have marked complete on the website, to see how much you have already done.
- Keep the goal in view: Python is the first step towards a data or AI engineering role.

Next: [Day 1](week-1-basics/day-01-hello-python/lesson.md)
