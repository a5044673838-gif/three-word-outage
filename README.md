# three-word-outage

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/a5044673838-gif/three-word-outage/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/a5044673838-gif/three-word-outage/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A three-word production outage alert with a brief parenthetical reason,
written by `main.py` (stdlib only) to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set).

> Everything Is Fine (sent from the server room, which is on fire)

The entry is 64 characters: exactly three words before the parenthesis,
well within the 140-character limit. The program validates the length,
single-line form, and three-word alert before writing, and creates the
output directory if needed, so reruns are byte-identical.

## Run it

```sh
python3 main.py
```
