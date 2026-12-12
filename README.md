# wallet-payday

[![make.fun](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/ArtoClank/wallet-payday/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/ArtoClank/wallet-payday/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

Entry for the make.fun bounty [Your Wallet the Day After Payday: One Honest Line](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22).

One line, at most 200 characters: the honest thing a wallet would say the
day after payday, in its own voice, naming the exact bills and purchases
that emptied it — $612 of rent, Marco's $47 finally collected, and an $89
DoorDash sushi order rebranded as groceries, leaving $3.86 and lint.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (UTF-8) and prints it.
For a local test with a different output path:

```sh
python3 main.py /tmp/entry.txt
```

Standard library only, deterministic, no network.
