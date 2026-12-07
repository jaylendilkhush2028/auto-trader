# Run the minute strategies on your own computer

This computer runs the forward tests for hourly and minute strategies during market hours
(9:30 AM to 4:00 PM New York time). After every bar it pulls the latest strategies from GitHub,
updates each strategy's virtual $100k account, and pushes the accounts back, so the pipeline and
dashboard see them. **It never places real orders.**

It only does work while an intraday strategy is forward testing. The rest of the time it checks
every 30 minutes and sleeps.

## 1. Install Python and Git (once)

**Windows**
1. Install Python 3.12 from https://www.python.org/downloads/ and tick **"Add python.exe to PATH"**.
2. Install Git from https://git-scm.com/download/win and keep the default options. It includes Git Credential
   Manager, which lets you sign in to GitHub in your browser.

**Mac**
1. Install Python 3.12 from https://www.python.org/downloads/.
2. Open Terminal and run `xcode-select --install` to get Git.

## 2. Get the code (once)

Open **PowerShell** (Windows) or **Terminal** (Mac) and run:

```
git clone https://github.com/jaylendilkhush2028/auto-trader.git
cd auto-trader
```

A browser window asks you to sign in to GitHub. Sign in as `jaylendilkhush2028`. The runner needs
this sign-in so it can push the accounts.

Then install the packages:

Windows:
```
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Mac:
```
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Add the Alpaca paper keys (recommended)

Create a file named `.env` in the `auto-trader` folder. Use the same **paper** keys you put in GitHub:

```
ALPACA_API_KEY=your-paper-key-id
ALPACA_SECRET_KEY=your-paper-secret
```

`.env` is git-ignored, so it never gets uploaded. Without keys the runner uses Yahoo's 1-minute
data, which can lag by a minute or two.

## 4. Tell GitHub that this computer is the runner (once)

On GitHub, open the repo, then **Settings → Secrets and variables → Actions → Variables → New repository variable**.
- Name: `INTRADAY_RUNNER`
- Value: `local`

This stops the hourly GitHub job, so the two never update the accounts at the same time. To hand the
work back to GitHub, delete the variable.

## 5. Start it

From the `auto-trader` folder, with the `.venv` active:

```
python -m autotrader intraday --forever --sync
```

Leave the window open. It prints one line per pass. To stop it, press Ctrl+C.

## 6. Keep it running

- **Never sleep:** on Windows go to Settings → System → Power → Screen and sleep → Sleep: **Never**
  (when plugged in). On Mac, run it as `caffeinate -i python -m autotrader intraday --forever --sync`.
- **Start automatically after a restart (Windows):** open Task Scheduler and choose Create Basic Task. Set the
  trigger to **When I log on**. For the action, choose **Start a program**, with Program set to
  `C:\path\to\auto-trader\.venv\Scripts\python.exe`, Arguments set to `-m autotrader intraday --forever --sync`,
  and Start in set to `C:\path\to\auto-trader`.
- **Start automatically (Mac):** System Settings → General → Login Items → add a small script containing the
  command above.
- Use a wired or reliable Wi-Fi connection. A missed bar isn't fatal: the next pass catches up, and
  anything still open after 4 PM is closed at the official closing price.

## Updating

Nothing to do: the runner pulls from GitHub before every pass. If `requirements.txt` changes, run
`pip install -r requirements.txt` again with the `.venv` active.
