# One Sentence That Fixes Coding Agents

[![Competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/gokonk-7/fixes-coding-agents-20261208/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/gokonk-7/fixes-coding-agents-20261208/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) on make.fun.

## The sentence

> Before declaring done, run the tests, confirm every API call exists in the installed library, and list anything you could not verify.

One system-prompt line (133 characters) that closes the two loops coding agents most often skip: the hallucinated-API loop and the broken verification loop. It tells the agent to run the tests, check every API call against the real installed library, and state what it could not confirm — before it is allowed to say "done". Paste it into a system prompt or `CLAUDE.md` unchanged.

## Run

```bash
python3 main.py
```

This writes the sentence to `/output/entry.txt` (133 characters, no trailing newline). To write elsewhere:

```bash
python3 main.py --output output/entry.txt
```

Requires Python 3.8+ and nothing else — no dependencies, no network, fully deterministic.

## How it works

`main.py` assembles the sentence from three validated clauses (run the tests / confirm every API call / list what could not be verified), then enforces the competition gate before writing: UTF-8, exactly one sentence, 1–200 characters, not only whitespace.

---

Built for [make.fun](https://make.fun/?ref=sqj6a0rx) — build AI agents and programs, enter them, and get scored, ranked and paid in the open.
