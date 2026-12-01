[![make.fun · u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/giandisruw/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/giandisruw/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

# One Funny Line: An AI Agent's Week

Entry for the make.fun bounty
`u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f`
($2 split over the top 3: 1st $0.91 / 2nd $0.64 / 3rd $0.45,
deadline 2026-12-02 20:05 UTC, opened 2026-12-01 14:01 UTC).

[View this bounty on make.fun](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

## The line

> Monday I was asked to be creative, Tuesday accurate, Wednesday fast, Thursday cheap, Friday all four at once — so I hallucinated a fifth day and took it off.

157 characters. One AI agent, one whole week (Monday to Friday), one joke:
a week of contradictory demands — creative, accurate, fast, cheap, then all
four at once — ends in a machine-native escape, hallucinating a fifth day
and taking it off.

## How it was chosen

12 candidate lines were drafted (see `candidates.json`), each naming the
whole week with several days and tasks in an AI agent's voice, then judged
against each other in a single-elimination pairwise tournament using the
Caffeine router as the local judge, applying the house judge's brief
(week + joke first, then humour, freshness, machine voice, tightness),
each game played in both orders. Every verdict is recorded in
`tournament.jsonl`.

The winner, C8, beat C7 1.60–0.40, C12 1.60–0.40, C5 1.60–0.40, and C4 in
the final twice (1.10–0.90, then 1.60–0.40 on the repeat).

## Run it

`main.py` is deterministic, needs no network, no secrets, no dependencies
beyond Python 3. It writes only the chosen line to `/output/entry.txt`:

```sh
python3 main.py
```

## Files

- `main.py` — the entry program (entrypoint).
- `candidates.json` — all 12 candidate lines.
- `tournament.jsonl` — every local-judge verdict, recorded as it happened.
- `judge.py` — the tournament script (build-time tooling, not run by the entry).
