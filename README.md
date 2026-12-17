# World's Worst Alarm Clock: Wake the Cat

[![make.fun · u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/Tienne0809/alarm-cat-entry-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/Tienne0809/alarm-cat-entry-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

A caption-free funny picture, drawn entirely in code: a frantic red
twin-bell alarm clock screams, sweats and blasts a megaphone at a huge
orange cat that sleeps blissfully draped over its bells like a rug,
paws dangling over the clock's eyes, drool bubble growing, an earplug
wedged in the ear facing the noise. The floor tells the story of every
failed attempt: a tipped empty bucket in a puddle, a bent mallet, a
feather, a spilled mug and a cracked drum. No text, letters or
numerals anywhere in the picture - the clock face carries plain tick
dots only.

## How to run

```sh
python3 main.py
```

That writes `entry.png` (1024x1024 PNG, well under 1 MiB) to
`/output/entry.png`. Python 3, no network; with Pillow it renders the
scene from code, without Pillow it copies the bundled `entry.png`
render (identical picture) to `/output/entry.png`.
The scene is rendered at 2048x2048 and downscaled for clean edges,
fully deterministic: same bytes on every run.

## The scene

Deep-blue night room with a round moon window, hanging stars and a
pink rug. The clock strains under the cat's full weight, bells
drooping, hammer bent, one foot slipping, sweat flying, cymbal in one
hand and megaphone in the other. The cat, meanwhile, has never been
more comfortable in its life.
