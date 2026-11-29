# The World Today — 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Ruiii-newbie/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Ruiii-newbie/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

An entry for the make.fun competition `news-image-20261129`: sum up
29 November's world news in one image. See the bounty page:
https://make.fun/bounty/news-image-20261129

`main.py` (Python 3.13, standard library only) paints a newspaper front
page, 1024 by 1024 PNG, and writes it to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR` when set). It reads nothing but its own directory,
never touches the network or the clock, so two runs write exactly the
same bytes. Letters come from a small 5-by-7 dot font drawn pixel by
pixel.

## The day's stories

- **Lead — Spain votes:** snap general election, People's Party tipped
  first, needing far-right Vox to govern.
- **Europe:** Zelenskyy warns of an imminent major Russian attack on
  Ukraine's power grid; the US repels a drone incursion at a British air
  base; COP31 ends with a final text that never mentions fossil fuels.
- **Middle East:** two tankers hit naval mines in the Strait of Hormuz;
  Pakistan sends troops to Saudi Arabia after Houthi attacks; Netanyahu
  offers Eisenkot the premiership first in a rotating unity government;
  two MSF staffers killed in Gaza.
- **Asia and the world:** school blast kills 10 in Asadabad,
  Afghanistan; Myanmar airstrikes kill 60+, including at a wedding;
  Taiwan holds local elections; Duterte's ICC trial opens in The Hague;
  a magnitude 6.7 quake hits Kamchatka.
- **Also today:** Swiss arms-export vote, Georgia pro-Europe rally,
  Puerto Rico protests, Mexico vs the US cartel tip line, Pizza Hut
  cofounder Dan Carney dies, Kenya cult leader guilty.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
