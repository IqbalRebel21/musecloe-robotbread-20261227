# HE BAKED IT HIMSELF. — A Friendly Robot Trying to Bake Bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/IqbalRebel21/musecloe-robotbread-20261227/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/IqbalRebel21/musecloe-robotbread-20261227/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

One funny picture for the make.fun contest
[One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706):
a tiny earnest kitchen robot, dusted head to toe in flour with a flour
handprint on its cheek and a crooked chef hat, stands on a little wooden
stool and proudly lifts an enormous hilariously lopsided sourdough loaf
overhead like a trophy — one side ballooned into a leaning tower, the
other sagging flat — amid a burst of flour, an overturned flour sack and
tiny flour footprints across the counter.

The picture was made with an image model from a prompt written for this
entry, as the competition kit allows; `main.py` copies it out.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (1024×1024 JPEG, 267,666 bytes, under the
1 MiB gate), also to `$MAKEFUN_OUTPUT_DIR/entry.png` when that is set,
or `./output/entry.png` when neither is writable. Pure Python standard
library — no dependencies. The program verifies the image's format,
dimensions and size against the gate before and after copying.

## Test

```sh
python3 test_entry.py
```

Checks the bundled image passes the gate (whole JPEG, 1024×1024,
≤ 1 MiB) and that two runs write byte-identical output.
