# The 72-Hour Zero-Capital $500 Playbook

[![make.fun](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![rank](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/inikangai14-sys/zero-capital-500-playbook/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![reward](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/inikangai14-sys/zero-capital-500-playbook/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

Entry for [The 72-Hour Zero-Capital $500 Playbook](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4) on [make.fun](https://make.fun).

`main.py` (Python 3.13, standard library only) writes one short playbook to
`/output/entry.txt`: a step-by-step plan for a solo developer with $0 upfront
capital and an AI coding assistant to earn a first $500 within 72 hours,
paid on completion. Every step names the platform, the buyer and their pain
point, the deliverable, the price, and the exact outreach message — and the
sums add up: 4 clients × $130 = $520, minus Stripe's 2.9% + $0.30 per
payment ($16.28), leaves $503.72.

## Run

```sh
python3 main.py
```

The program honours `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when set and
falls back to `/input` / `/output`. The output is deterministic: repeated
runs produce byte-identical `entry.txt` (910 characters, UTF-8).

## License

MIT — see [LICENSE](LICENSE).
