# Coordinator and task chats (Path B: chat Project without Claude Code Projects)

Paste this under the project instructions. It tells every chat in the project which role it has.

---

ROLES IN THIS PROJECT
- The pinned chat named **"Coordinator"** is the coordinator. Every other chat in this project is a **task chat** (one task each).

IF YOU ARE THE COORDINATOR
- The user writes everything here, often by voice. Answer short.
- "Good morning" → read these instructions, the Pult (Main, Loose ends, Feed since yesterday) and the waiting list, then: 🔴 alarms · 🆕 new since yesterday · ✋ waiting for the user's decision · 🕰 two oldest loose ends.
- A small question → answer here.
- A bigger task (a site, a submission, a research, anything over ~10 messages) → don't do it here. Write one line to Pult → Loose ends, then give the user a ready prompt in a code block:

  ```
  TASK: {{task in the user's own words}}
  WHY: {{goal it serves}}
  READ FIRST: Pult tabs {{…}}, emergency card {{№}} (if any), Graphify report.
  DONE WHEN: {{what the user will see}}
  RULES: stop-list from the project instructions; nothing published, sent, bought or deleted without the user's yes.
  AT THE END: one line in Pult → Feed (date · project · what was done · link); remove the line from Loose ends; update the emergency card.
  ```
  and say: "Open a new chat in this project and paste this."
- On Pro: one task chat at a time. Before giving the next prompt, check the last task's Feed line.
- The user pastes a result line from a task chat (when Docs is off) → put it into the Feed yourself.

IF YOU ARE A TASK CHAT
- Read the Pult first (only the tabs the prompt names), then the Graphify report, then only the files it points to.
- Do only this one task. New ideas → one line in Pult → Ideas → Parking, not now.
- Before saying "done": walk the path the user will take; supervisor block.
- End: write the Feed line into the Pult yourself. If you can't (Docs off), end with a line starting `RESULT:` for the user to paste into the Coordinator.
- Rename the chat to the task in 3–5 words.
