# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ciqqqs-stack/makefun-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ciqqqs-stack/makefun-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A single system-prompt line for AI coding agents, written to `/output/entry.txt` by `main.py`. It targets the broken verification loop — agents declaring work done without running the project's tests, and staying silent about what they could not verify:

> Never call a task done until the project's own tests pass in a fresh run; if you cannot run them, name exactly which tests you skipped and why.

143 characters. It closes the loop twice: run the tests before claiming done, and if you cannot run them, state exactly what went unverified — so the line is pasteable into a system prompt or `CLAUDE.md` unchanged.

## Run it

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt` (UTF-8, single line, 1–200 characters, mode `0644`), then re-reads the file and verifies the bytes match.
