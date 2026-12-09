# The MacBook strategy tester

Tests daily strategies nonstop on the MacBook, without using GitHub Actions minutes. It only backtests: it never
places orders and needs no Alpaca keys.

```
~/auto-trader/scripts/laptop.sh status
~/auto-trader/scripts/laptop.sh stop
~/auto-trader/scripts/laptop.sh start
```

- **Starts by itself** when you log in after a restart. It stops when the lid is closed and resumes when it opens.
- **Stays out of the way:** at most 4 of the 8 cores at low priority, with no hourly limit. It pauses on battery
  below 40% and continues when plugged in. While plugged in with the lid open, it keeps the Mac from sleeping.
- **Saves every 10 minutes** to `state/laptop/` on GitHub. Local results are deleted only after GitHub is confirmed to
  hold the same file. If a backup fails it retries every 5 minutes, and testing pauses after 6 hours without one.
- **What stays on the Mac:** the code, price data, a log, and a list of short fingerprints so ideas aren't repeated.
  Once a day it also drops old git history from the folder, since GitHub has all of it.
- **The best strategies that pass here** (up to 20 per GitHub run, one per idea) go to the front of the GitHub queue, are tested again there, and only
  then can start a paper forward test. The other passes stay on record in `state/laptop/`.
- Settings are under `laptop:` in `config/settings.yaml`.

## Setting it up again

```
git clone --filter=blob:none --no-checkout https://github.com/jaylendilkhush2028/auto-trader.git ~/auto-trader
cd ~/auto-trader
git sparse-checkout set --no-cone '/*' '!/state/*' '/state/laptop/' '!/state/laptop/batches/' '!/strategies/rejected/'
git checkout main
python3.12 -m venv .venv
scripts/laptop.sh start
```

The sparse checkout keeps old results off the laptop. To browse everything (or run `serve`), clone the repo to
another folder.
