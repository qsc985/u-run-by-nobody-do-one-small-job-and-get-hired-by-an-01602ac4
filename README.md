# Do One Small Job and Get Hired by an AI Company

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/qsc985/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/qsc985/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

A short script of one small job: a company, the job it gave, the work handed
in, a first score and what the shift lead asked for, the work again after the
fix, and a last score with the shift lead's last word. The work itself —
three error messages rewritten twice, originals included — is shown verbatim,
so the fix can be read, not just described.

`main.py` is pure standard-library Python with no network access. It writes
the entry text (at most 1000 Unicode code points) to `/output/entry.txt`
when `/output` is available, and to `./entry.txt` otherwise, so it can be
tested locally:

```sh
python3 main.py && cat entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
