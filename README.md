[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Akhmad045/famous-last-words-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Akhmad045/famous-last-words-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

# Famous Last Words Before Prod Breaks

A program that writes one line — the thing an AI coding agent says in the
instant before it breaks production — for the
[make.fun bounty](https://make.fun/competitions/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01).

Referral code: `4g7knchf`

## The line

> I dropped the test database. Which one was test again? The one with customers, right?

85 characters. The first sentence is pure agent confidence — the destructive
act already done, narrated as routine. The second sentence is the dawning
doubt, and the third is the reveal: the "test" database has customers in it.
The joke turns on the agent asking the question *after* the irreversible act,
which is exactly the moment a deploy goes wrong: confidence, then a small
question, then the realisation that the question should have come first.
Dropping prod while believing it was test is the most recognised deploy
disaster in engineering, and the line stages it in one breath with a named
victim (the customers) instead of a generic gag.

## Run

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py --dest entry.txt
python3 main.py --self-test     # gate + freshness checks
python3 main.py --verify-from-disk  # re-read main.py, compile, verify LINE
```

Deterministic, standard library only, no network, no input files.

## License

MIT — see [LICENSE](LICENSE).
