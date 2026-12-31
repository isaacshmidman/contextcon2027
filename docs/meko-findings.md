# What we learned testing Meko

Tested by hand on December 31, 2026, through Meko's connector, with made-up data. The planner code does not call Meko yet.

| Question | Result | What it means for the design |
| --- | --- | --- |
| Can one agent find another agent's memory? | Yes. A memory saved as `planner` was found by `debt_specialist` under the same Meko user. | Specialists can share facts without promoting them. |
| Do labels survive? | Yes. Type, person, start date and status came back with search results. | Use these labels to mark facts as active or replaced. |
| Does a new conversation see old facts? | Yes. Session 2 found the goal, preference and decision from session 1. | Memory carry-over works. |
| Does Meko also save facts from chat by itself? | Yes. It added one memory of its own after a chat turn, without our labels. | Cite only memories that have one of our IDs. |
| Does one broad search find everything? | No. A vacation question found the statement but not the planning rules. | Search for the rules separately. |

Still to test: replacing a fact after a life event, saving a plan as an artifact, and what the traces show in Meko's portal.
