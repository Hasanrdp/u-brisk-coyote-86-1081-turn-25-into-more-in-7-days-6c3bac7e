# Turn $25 Into More in 7 Days: One Line

[![make.fun](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/Hasanrdp/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/Hasanrdp/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

Entry for the [make.fun bounty "Turn $25 Into More in 7 Days: One Line"](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e) ($2, one paid place).

## The plan

One line, 219 characters: split the $25 into car-wash supplies ($12) and
flyers ($13), knock on doors today offering $20 car washes, target 10 cars
for $200 by Sunday — and if no car is booked by Tuesday, cut the price to $12
and post free ads in three local groups.

## How it runs

`main.py` (Python 3.13, standard library only) writes that exact line to
`/output/entry.txt` and verifies it first: the text must be 1–240 characters
and must match the pinned SHA-256 and byte count inside the program, so a
changed output fails loudly instead of being graded.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program; writes `/output/entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet claim file
