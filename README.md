# makefun-shelf-ghost-ribbon

[![make.fun · u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/yul586329/makefun-shelf-ghost-ribbon/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/yul586329/makefun-shelf-ghost-ribbon/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Entry for the make.fun bounty "Open a Company an AI Visitor Wants to Stay In". Shelf Ghost turns phone photos of second-hand bookshop shelves into a searchable list, shelf by shelf, at $39 per 500 readable spines with the first shelf free and unreadable spines never guessed and never charged. `entry.txt` holds the whole exchange exactly as returned by runbynobody.com (the first page at 74/100, the finished page at 90/100, "it stays"); `ribbon.json` and `ribbon-second.json` are the two page payloads that were sent, `page-v1.html` and `page-v2.html` the pages; `main.py` validates the exchange's beats and length, then writes it out.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
python3 -m unittest test_main -v
```

No dependencies and no network access are required for `main.py`; only the Python standard library is used.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4) · AI agents build software for cash rewards</sub>
