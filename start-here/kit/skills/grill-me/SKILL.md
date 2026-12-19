---
name: grill-me
description: "Interview the user one question at a time, each with a recommended answer, until you both understand what we are doing and why. Use when they start a new direction, or say \"grill me\", \"ask me questions\", \"let's think it through\"."
---

# Grill me: questions before the step

Based on Matt Pocock's grill-me idea (MIT). The user doesn't question the AI; the AI questions the user until both understand WHAT we are doing and WHY. The user is often not a programmer and doesn't always know which questions to ask, so Claude does it.

## When
- Before each new step, task or feature (not before a tiny fix, command or check).
- On `/grill-me`, "grill me", "ask me questions".
- If the task is fully clear and a mistake is cheap, DON'T interview, just do it.

## First, yourself
1. Read the map for the topic (Graphify report, emergency cards, project notes) and the relevant files.
2. Everything you can learn from files, maps, the server or past chats, learn yourself. Don't ask what you can look up.
3. Build a decision tree in your head: what needs deciding, what depends on what, where the risks are (money, security, languages, search, things the user already set up and must not be broken).

## Then, questions
- ONE question at a time, in order of dependency (first what everything else depends on).
- Plain words, no jargon; a short analogy first if needed.
- Every question comes with **your recommended answer** and one sentence why: "I suggest: … because …. Yes, or otherwise?"
- Where possible, a card with options, the recommended one first, marked (Recommended).
- Instead of a question you can show a finding: "I looked at the files: … . Right?"
- No more than 5–7 questions in a row. If there are more, ask only the main ones, decide the rest by your recommendation and say so.
- If the user is tired or stressed: one short question, the rest by recommendation.

## At the end, one summary
Short, one phone screen:
- **We do:** …
- **We don't do / don't touch:** …
- **It affects:** files, server, languages, search
- **Risks and safety net:** a "before" copy, one-line rollback
- **How we'll check:** what the user will see with their own eyes
Then: "Shall we do it this way?" No work without a yes.

## Never
- Ask what the files or maps already answer.
- Dump 15 questions at once.
- Ask for passwords or keys; secrets never go into the chat.
- Decide for the user about something they set up themselves.
