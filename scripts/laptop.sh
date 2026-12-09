#!/bin/bash
# The MacBook strategy tester: scripts/laptop.sh start | stop | status
set -u
cd "$(dirname "$0")/.." || exit 1
DIR="$PWD"; LABEL=com.autotrader.laptop
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"; LOG="$DIR/data/laptop/tester.log"
DOMAIN="gui/$(id -u)"
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export GIT_TERMINAL_PROMPT=0
# one thread per worker process, so 4 workers use 4 cores
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p data/laptop

case "${1:-status}" in
  start)
    mkdir -p "$HOME/Library/LaunchAgents"
    cat > "$PLIST" <<XML
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$DIR/scripts/laptop.sh</string><string>run</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>ThrottleInterval</key><integer>60</integer>
  <key>Nice</key><integer>10</integer>
  <key>LowPriorityIO</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
XML
    launchctl bootout "$DOMAIN/$LABEL" 2>/dev/null && sleep 2
    launchctl bootstrap "$DOMAIN" "$PLIST" && echo "Tester started. It also starts by itself after a restart." ;;
  stop)
    launchctl bootout "$DOMAIN/$LABEL" 2>/dev/null
    rm -f "$PLIST"
    sleep 2
    echo "Tester stopped. Saving the last results to GitHub..."
    .venv/bin/python -m autotrader laptop --backup-now && echo "All saved." \
      || echo "Not saved yet: results are kept in $DIR/data/laptop. Run this again when you're online." ;;
  status)
    launchctl print "$DOMAIN/$LABEL" >/dev/null 2>&1 && echo "Tester: ON" || echo "Tester: OFF"
    tail -n 5 "$LOG" 2>/dev/null ;;
  run)   # used by launchd
    [ "$(stat -f%z "$LOG" 2>/dev/null || echo 0)" -gt 5000000 ] && : > "$LOG"
    .venv/bin/pip install -q --disable-pip-version-check -r requirements.txt || true
    # -s: no idle sleep while plugged in (closing the lid still sleeps; testing resumes on wake)
    exec /usr/bin/caffeinate -s .venv/bin/python -u -m autotrader laptop ;;
  *) echo "Use: scripts/laptop.sh start | stop | status"; exit 1 ;;
esac
