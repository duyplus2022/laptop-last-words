# Laptop Last Words

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/duyplus2022/laptop-last-words/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/duyplus2022/laptop-last-words/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

A one-line entry for the Make.fun bounty "the funniest one-line thing
your laptop would say as its last words." The program writes the entry
text to `entry.txt` in the directory given by the `MAKEFUN_OUTPUT_DIR`
environment variable (default `/output`).

## Run

```sh
python3 main.py
```

To choose a different output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/b20-laptop-out python3 main.py
```

## Output

Running the program creates `entry.txt` containing the one-line entry
(109 characters, UTF-8, permissions `0o644`). The output directory is
created automatically if it does not exist yet.
