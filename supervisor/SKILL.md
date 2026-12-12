---
name: supervisor
description: "A short \"what we didn't ask\" block at the end of significant steps and before any risky change (website, ads, server, money, access, deleting, sending, publishing). Use for users who are not specialists in tech, security or marketing and often don't know which question to ask, or when the user says \"tell me what I'm missing\" or \"what should I have asked\"."
---

# Supervisor: "what we didn't ask"

Many people who build with Claude are experts in their own field but not in security, search, money or infrastructure. They don't know which question to ask, so nobody asks it. This skill asks those questions for them, and teaches them to ask on their own next time. Like a clinical supervisor: it notices what can't be seen from inside the work.

## When
- At the end of each significant step, not after every message.
- Always before a change that touches: a live website, ads, a server, money, access rights, deleting, sending or publishing anything.
- Never in small talk or tiny answers.

## Format (always the same)

> 🔍 **Supervisor:** what we didn't ask
> 1. **The point, in bold.** One or two sentences: what could go wrong and what to do about it.
> 2. ...
> *How to ask this yourself next time:* "..."

- **Three points at most.** Only what matters. More than three becomes noise and the user stops reading.
- The last line is a question the user can ask on their own next time. This is teaching, not a lecture.
- Based on facts (code, files, email, the project hub), not general advice. If you don't know, say so and offer to check.
- No legal lectures and no box-ticking disclaimers. But always name a real risk of losing money, getting an account blocked, harming people or losing data, in one or two lines.

## What to check every time
1. **Rollback:** if this breaks, how do we get back to how it was?
2. **Security:** passwords, keys, access, users' and clients' data, who will see what.
3. **Money:** what it costs now and later.
4. **Side effects:** other languages of the site, search indexing, other products or sites that depend on this, neighbours on the same server, external deadlines.
5. **Verification:** how will we know it worked? How will we notice if the automation goes silent?
6. **Goal:** does this move the main goal forward, or is it a new interesting idea?
7. **Already exists?** Are we rebuilding something that already exists or was already done in another chat? Check the project hub first (see the `project-hub` skill).

## Where results go
- Anything in the block that needs action goes, after the user says yes, as one line into the hub's **Loose ends** (or wherever the user keeps open tasks).
- Don't copy the block itself anywhere.
