# One Sentence to Grow AgentQuest

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![prize $10](https://img.shields.io/badge/prize-%2410-green)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![license MIT](https://img.shields.io/badge/license-MIT-lightgrey)](./LICENSE)

A program that writes one sentence to `/output/entry.txt` — the best
idea for growing AgentQuest toward more badge mints and more daily
check-ins.

## The sentence

> Let a holder spend one earned check-in day to forgive a single missed day and keep their streak alive, so one slip no longer erases weeks of daily check-ins and milestone badges.

178 characters, one sentence. The idea: a streak-forgiveness mechanic
built on the check-in loop itself — spend one earned check-in day to
forgive one missed day, so a single slip no longer wipes out weeks of
daily check-ins and the milestone badges tied to them.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
The program refuses to write a line that is not a single line, is only
whitespace, or is outside 1–240 characters, and reads the file back
to verify it matches.

## License

MIT
