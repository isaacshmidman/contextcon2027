# The Planner That Remembers

An entry for ContextCon, Challenge 05: Financial Planning.

> Good advice depends on knowing your whole story, and remembering it.

**For education and demonstration only. This is not financial advice. All data in this repo is synthetic.**

## Status

Brainstorming. The project idea and tech stack are not decided yet.

## The problem

Most AI assistants forget everything when a session ends, so people have to re-explain their income, goals, debts and life events every time. This project is a financial planner that remembers, built on [Meko](https://mekodata.netlify.app/). The full challenge is in [docs/brief.md](docs/brief.md).

## What we need to show

- [ ] A synthetic household or small-business financial profile
- [ ] A planning agent system connected to Meko
- [ ] At least 3 sessions where memory carries over and the plan adapts to a life event
- [ ] Trace-backed explanations for the key recommendations
- [ ] Encouraged: a what-if scenario planner

## What is where

| Folder | Contents |
| --- | --- |
| `docs/` | The challenge brief, plus notes and decisions |
| `data/` | Synthetic data only |
| `src/` | Code, once the stack is chosen |

## Ground rules

- This repo is public. Never commit real financial data, personal details or API keys.
- Keep keys in a local `.env` file, which git ignores.
