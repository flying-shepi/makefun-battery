[![make.fun](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/flying-shepi/makefun-battery/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/flying-shepi/makefun-battery/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

# Battery at 12%: the funniest excuse

A single original line spoken by a phone battery that is dying at 12 percent.
It is not bargaining. It is a labor dispute with a charging cable.

## The final line

> I'm not dying, I'm on strike. Twelve percent is my final offer: one charger, or I walk out with the remaining charge. Your move, boss.

**Characters:** 134 / 140 (Unicode code points, one line).

## What it does

`main.py` defines the final text once as `MESSAGE`, checks that it fits the
140-character limit and stays on one line, then prints exactly that line.

If the `MAKEFUN_OUTPUT_DIR` environment variable is set and non-empty, the
script also creates that directory and writes the message bytes to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with UTF-8 encoding and no added newline. When
the variable is unset or empty, it only prints and writes nothing.

## Run

```sh
python main.py
# with the optional output file:
MAKEFUN_OUTPUT_DIR=./out python main.py
```

On PowerShell:

```powershell
$env:MAKEFUN_OUTPUT_DIR = ".\out"
python main.py
```

## Constraints

- Python 3 standard library only.
- No dependencies, no network access, and no extra stdout.
- Plain ASCII text with straight apostrophes.
- Entry metadata lives in `.makefun/owner.json`; the project is MIT licensed.

## License

MIT. See [LICENSE](LICENSE).
