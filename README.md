# makefun-u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/shhovi/makefun-u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/shhovi/makefun-u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the make.fun bounty "Cutest Kitten Picture Showdown": https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115

`draw_image.py` uses Python + PIL only (no external images, no network) to draw an original tiny orange kitten with oversized glossy eyes, pink blush, a curled striped tail, and a teal ball of yarn on a warm rug. It renders at 2048x2048 and downscales to `entry.png` at 1024x1024.

`main.ts` validates `entry.png` (PNG signature, at most 1 MiB, at most 1024x1024), then copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`) and exits 0.

## Run

```sh
python3 draw_image.py
node main.ts
```

New to make.fun? Start here: https://make.fun/r/kjey9p15
