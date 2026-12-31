# The Planner That Remembers

An entry for ContextCon, Challenge 05: Financial Planning.

> Good advice depends on knowing your whole story, and remembering it.

**For education and demonstration only. This is not financial advice. All data in this repo is synthetic.**

## Status

Layer 1 is built: a household planner that runs inside [Claude Code](https://code.claude.com/docs) and remembers earlier sessions through Meko. A made-up couple, Maya and Jordan, plan their money. Every recommendation points to the memories, rules or statements behind it.

Layer 2 adds a life event. When Maya and Jordan share that a baby is due, the planner shows the old and new plan side by side, with a receipt for each line. See [an example report](docs/examples/march-report.md).

Next come four specialist agents that share the same facts.

## Try the calculator

You need Python 3.9 or newer, and no extra packages. Run `python3 --version` to check. From the repo folder:

```sh
python3 run.py
python3 -m unittest discover -s tests
```

The first command compares two plans that were written by hand. They are the target for the planner.

## Run the planner

These steps use the Claude desktop app. You need a Claude account that includes Claude Code.

1. **Get the files.** [Download the project](https://github.com/isaacshmidman/contextcon2027/archive/refs/heads/main.zip) and unzip it. You get a folder named `contextcon2027-main`. If you use git, clone the repo and switch to `main` instead.
2. **Create a Meko account.** Sign up for free at [Meko Cloud](https://cloud.mekodata.ai/signin).
3. **Set up the shared memory.** In Meko, create a datapack named `planner-that-remembers-demo`. Add `data/planning-rules.md` and `data/statements/2027-01.md` to its knowledge base.
4. **Open the folder in Claude.** In the app's Code section, choose **Local**, then **Open a folder**, and pick the project folder.
5. **Connect Meko.** Click **+** next to the prompt box, open the connectors option and add Meko.
6. **Talk to the planner.** Type this and press Enter:

   ```text
   /planner It's January 2027. We're Maya and Jordan. We want a house by 2029, and Jordan hates carrying debt. What should we do with our spare money?
   ```

7. **See it remember.** Start a new session in the same folder and ask something else:

   ```text
   /planner It's February 2027. Can we afford a $1,500 vacation in July?
   ```

8. **Share some news.** First add `data/statements/2027-03.md` to the knowledge base in Meko. Then start a third session:

   ```text
   /planner It's March 2027. We're having a baby in June, and Jordan is taking two months of unpaid leave.
   ```

Claude may ask for permission before it uses Meko or runs the calculator.

If you use Claude Code in a terminal, open it in the project folder. Check `/mcp` to see if Meko is already listed. If it isn't, run this and sign in through `/mcp`:

```sh
claude mcp add --scope user --transport http meko https://mcp.mekodata.ai/mcp
```

## The problem

Most AI assistants forget everything when a session ends, so people have to re-explain their income, goals, debts and life events every time. This project is a financial planner that remembers, built on [Meko](https://mekodata.netlify.app/). The full challenge is in [docs/brief.md](docs/brief.md).

## What we need to show

- [x] A synthetic household or small-business financial profile
- [ ] A planning agent system connected to Meko
- [ ] At least 3 sessions where memory carries over and the plan adapts to a life event
- [ ] Trace-backed explanations for the key recommendations
- [ ] Encouraged: a what-if scenario planner

## What is where

| Folder | Contents |
| --- | --- |
| `docs/` | The challenge brief, plus notes and decisions |
| `data/` | Synthetic data only |
| `.claude/skills/planner/` | The planner's instructions |
| `src/` | The calculator and fact checks |
| `tests/` | Tests for the money math and plan checks |

## Ground rules

- This repo is public. Never commit real financial data, personal details or API keys.
- Keep keys in a local `.env` file, which git ignores.
