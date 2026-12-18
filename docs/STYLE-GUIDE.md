# Writing Style Guide

This guide defines how every lesson and practice file in this repository is written. All weeks follow it.

## 1. Tone

- Clear, direct and professional. Write like good technical documentation, in plain sentences.
- Simple does not mean basic. Use the correct technical word, then explain it in plain English.
- No emojis anywhere: not in headings, not in body text, not in code or sample output.
- No jokes, slang, hype or exclamation marks ("superpower", "dangerous", "Yay", "mind-blowing").
- Short sentences. One idea per paragraph. Prefer active voice ("Python evaluates the expression").

## 2. Terminology

- Always use the correct Python term. Examples: *statement*, *expression*, *evaluate*, *literal*, *object*, *type*, *assignment*, *operator*, *operand*, *function call*, *argument*, *return value*, *built-in function*, *method*, *keyword*, *identifier*, *iterable*, *iteration*, *block*, *mutable*, *immutable*, *sequence*, *key-value pair*, *exception*, *traceback*.
- The first time a term appears in a lesson, write it in **bold** and define it in one sentence.
  Example: "`age = 24` is an **assignment statement**. It binds the name `age` to the integer object `24`."
- Every term defined in a lesson also appears in that lesson's **Key Terms** table.
- After a term is introduced, use it consistently. Do not switch between synonyms.

## 3. Structure of `lesson.md`

1. `# Day N: Topic`
2. One-paragraph overview of what the lesson covers and why it matters.
3. **Objectives** — a bullet list starting "By the end of this lesson you will be able to:".
4. **Key Terms** — table: `Term | Meaning | Example`.
5. **Recall** (Day 2 onward) — 3 questions from earlier days, answers in `<details>`.
6. Numbered sections (`## 1. ...`). Each section: explanation, code example, output, and a short note on how it works.
7. A real-world example in at least two sections (Indian context is fine: UPI, IRCTC, cricket scores, food delivery), described in neutral language.
8. **Common Errors** — table: `Code | Error | Cause | Fix`.
9. **Summary** — a compact reference code block of everything covered.
10. **Self-Check** — 5 questions, answers inside `<details><summary>Answers</summary>`.
11. Link to `practice.md`.

## 4. Structure of `practice.md`

1. `# Day N: Practice`
2. **Instructions** — type everything; attempt for 20 minutes before opening a hint; no full solutions are provided; save files in `my-code/`.
3. `## Level 1: Fundamentals`, `## Level 2: Application`, `## Level 3: Challenge` — 8 exercises total.
4. Each exercise: task description, expected output, then hints in `<details><summary>Hint</summary>`. Never a full solution.
5. `## Project: <name>` — requirements as a checklist, a sample run, and optional extensions.
6. `## Completion Checklist`.
7. Link to the next day.

## 5. Code

- Every runnable example must run on Python 3.12+ and the shown output must match exactly.
- Follow PEP 8: `snake_case` names, 4-space indentation, spaces around operators.
- Use clear variable names (`total_price`, not `tp`).
- Output text in examples is plain: use words like `Payment successful`, not symbols.
