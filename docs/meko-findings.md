# What we learned testing Meko

Tested by hand on December 31, 2026, through Meko's connector, with made-up data. These tests came before the `/planner` command.

| Question | Result | What it means for the design |
| --- | --- | --- |
| Can one agent find another agent's memory? | Yes. A memory saved as `planner` was found by `debt_specialist` under the same Meko user. | Specialists can share facts without promoting them. |
| Do labels survive? | Yes. Type, person, start date and status came back with search results. | Facts keep their type, person and date. To change one, we save a new fact that names the one it replaces. |
| Does a new conversation see old facts? | Yes. Session 2 found the goal, preference and decision from session 1. | Memory carry-over works. |
| Does Meko also save facts from chat by itself? | Yes. It added one memory of its own after a chat turn, without our labels. | Cite only memories that have one of our IDs. |
| Does one broad search find everything? | No. A vacation question found the statement but not the planning rules. | Search for the rules separately. |

A fresh session later followed the planner's steps and recalled the vacation decision from Meko. It could only guess at the reason, so every new decision now has to save one. It also needed a separate search for the statement.

A March session then changed the plan after the baby news. New decisions replaced the old ones without deleting them, and the plan was saved as an artifact and fetched back by its content hash. The hash is stored in the decision, because agents can't list artifacts.

Still to test: what the traces show in Meko's portal.
