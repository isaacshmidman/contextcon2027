# The Planner That Remembers

An entry for ContextCon, Challenge 05: Financial Planning.

> Good advice depends on knowing your whole story, and remembering it.

**For education and demonstration only. This is not financial advice. All data in this repo is synthetic.**

## Status

Layer 1 is built: a household planner that runs inside [Claude Code](https://code.claude.com/docs) and remembers earlier sessions through Meko. A made-up couple, Maya and Jordan, plan their money. Every recommendation points to the memories, rules or statements behind it.

Next comes the life event: the plan changes when a baby is due.

## Try the calculator

You need Python 3.10 or newer, and no extra packages. From the repo folder:

```sh
python3 run.py
python3 -m unittest discover -s tests
```

The first command compares two plans that were written by hand. They are the target for the planner.

## Set up Meko

1. Create a free account at [Meko Cloud](https://cloud.mekodata.ai/signin).
2. Connect Meko to Claude Code. If you already connected Meko on claude.ai and use the same account in Claude Code, check `/mcp` first, because it may already be listed. Otherwise run this and sign in through `/mcp`:

   ```sh
   claude mcp add --scope user --transport http meko https://mcp.mekodata.ai/mcp
   ```

3. In Meko, create a datapack named `planner-that-remembers-demo`.
4. Add `data/planning-rules.md` and `data/statements/2027-01.md` to its knowledge base.

## Talk to the planner

Open Claude Code in the repo folder and type:

```text
/planner It's January 2027. We're Maya and Jordan. We want a house by 2029, and Jordan hates carrying debt. What should we do with our spare money?
```

Then start a new session and ask something else, such as:

```text
/planner It's February 2027. Can we afford a $1,500 vacation in July?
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
