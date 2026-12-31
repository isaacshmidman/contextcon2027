# The Planner That Remembers

An entry for ContextCon, Challenge 05: Financial Planning.

> Good advice depends on knowing your whole story, and remembering it.

**For education and demonstration only. This is not financial advice. All data in this repo is synthetic.**

## Status

Building layer 1 of a household planner. A made-up couple, Maya and Jordan, plan their money, and the plan changes when a baby is due. Every line of the plan points to the memories, rules or statements behind it.

The sample household, calculator and plan comparison work. The AI agents and the Meko connection come next, so the two plans are written by hand for now.

## Try it

You need Python 3.10 or newer, and no extra packages. From the repo folder:

```sh
PYTHONPATH=src python3 -m planner
python3 -m unittest discover -s tests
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
| `src/` | Python code |
| `tests/` | Tests for the money math and plan checks |

## Ground rules

- This repo is public. Never commit real financial data, personal details or API keys.
- Keep keys in a local `.env` file, which git ignores.
