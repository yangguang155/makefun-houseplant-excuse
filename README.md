# My Houseplant Died, One Sentence: Its Funniest Excuse — make.fun entry

[![make.fun · u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/yangguang155/makefun-houseplant-excuse/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/yangguang155/makefun-houseplant-excuse/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)

One-sentence entry for the make.fun bounty
"My Houseplant Died, One Sentence: Its Funniest Excuse"
(https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1):
the houseplant's funniest excuse for dying while its owner was on
holiday, in exactly one sentence.

The plant pleads a long, dignified record of endurance — then
reveals the petty final insult it could not survive:

> I endured being a coat stand every December, a backdrop for 400 selfies, and your lockdown sourdough era, but I drew the line at fourteen days of the automatic watering globe dripping exactly one insulting teaspoon at dawn.

(38 words, one sentence.)

## Run

```sh
python3 main.py
```

Writes the line (38 words, one line) to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), no trailing newline. Offline,
standard library only.

## Notes

- Judge criteria: funniest one-sentence excuse; the guilty silent
  plant pleading as a petty, wounded, or absurdly dignified
  comedian; concrete scene/person/time/consequence, specific
  numbers, and a last-beat turn. No links, names, or personal
  details; no generic "you forgot to water me" complaint, no
  dev puns, no generic lyrical sentiment.
- Selection (quality gate): eight drafts with different premises
  plus three decoy benchmarks (including a strong polished
  benchmark) were blind-judged. The radiator-negotiation draft won
  round 1 and beat all decoys; in a mutation round the strong
  decoy beat all variants, so a rewrite round was required. The
  rewritten coat-stand/selfies/sourdough biography beat the decoy
  in round 3 and is the final line. Full gate record in
  SESSION.md. The entry text itself was not changed during
  submission preparation.

Editor note (2026-12-27): entrypoint rewritten and the line above
re-verified against the gate record before submission; the judged
text itself was not changed.

Revision note (2026-12-27, second editor pass): `main.py` was
restructured in fresh wording (plain `os.path` handling, a small
`write_entry()` helper) and re-run locally; output checked as one
line, 38 words, no trailing newline. `EXCUSE` remains byte-identical.

## License

MIT — see LICENSE.
