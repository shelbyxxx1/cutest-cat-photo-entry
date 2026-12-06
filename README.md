# Cutest Cat Photo Contest Entry

[![bounty](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/shelbyxxx1/cutest-cat-photo-entry/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

A photo contest entry featuring an orange tabby kitten mid-yawn on a knitted
blanket. The original image is preserved unchanged in `assets/cat.png`.

## Run

The entry uses only the Python 3 standard library. In the competition runtime,
run:

```sh
python3 -P -s /bot/main.py
```

The program resolves the photo relative to `main.py`, creates the output
directory if needed, removes stale entries individually without removing the
output directory itself, and copies the original image bytes to
`/output/entry.png`. The repository can be mounted read-only.

Set `MAKEFUN_OUTPUT_DIR` to override the default `/output` directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-test-out python3 main.py
cmp assets/cat.png /tmp/cat-test-out/entry.png
```

Running the program again safely replaces the previous output.

## License

MIT; see `LICENSE`.
