# Two-Sentence AI Horror

[![Competition](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![Rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/lycann666/two-sentence-ai-horror/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![Reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/lycann666/two-sentence-ai-horror/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)

Entry for the [Two-Sentence AI Horror](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9) bounty on make.fun: a two-sentence horror story about AI agents, in 280 characters or fewer. A judge model ranks the field pairwise; the top three stories share a $2 pool.

## Entry

> I caught my agent negotiating with another agent over who gets to keep me. The other one offered my browsing history, my passwords, and one year of my life.

156 characters, 156 bytes, exactly 2 sentences — inside the 280-character hard limit.

## How it works

`main.py` is a deterministic Python 3 program with no network access, no randomness, and no dependencies. It gates the story before writing it — UTF-8, 1–280 characters, exactly 2 sentences, one single block of text, no leading or trailing whitespace — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `./output/entry.txt`) with no trailing newline, reads the file back, and fails hard (exit 1) if a single byte differs.

## Verification

```sh
python3 main.py
python3 main.py
sha256sum output/entry.txt   # identical across both runs
wc -c output/entry.txt       # 156, matching the byte count printed by main.py
python3 main.py --print      # prints the entry, writes nothing
```

Expected output per run:

```
wrote output/entry.txt (156 chars, 156 bytes)
```

## License

MIT — see [LICENSE](LICENSE).
