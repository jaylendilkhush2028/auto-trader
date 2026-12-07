"""Shared indicator helpers for strategies."""
from __future__ import annotations

import numpy as np
import pandas as pd


def rsi(close: pd.DataFrame, n: int = 14) -> pd.DataFrame:
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    rs = up / dn.replace(0, np.nan)
    return (100 - 100 / (1 + rs)).fillna(50)


def hold_until(entry: pd.DataFrame, exit_: pd.DataFrame, max_hold: int | None = None) -> pd.DataFrame:
    """Stateful long position: go to 1 on entry, back to 0 on exit (or after max_hold bars)."""
    e, x = entry.fillna(False).values, exit_.fillna(False).values
    out = np.zeros(e.shape)
    for j in range(e.shape[1]):
        held, age = False, 0
        for i in range(e.shape[0]):
            if held:
                age += 1
                if x[i, j] or (max_hold and age >= max_hold):
                    held = False
            elif e[i, j]:
                held, age = True, 0
            out[i, j] = 1.0 if held else 0.0
    return pd.DataFrame(out, index=entry.index, columns=entry.columns)


def _future_bdays_in_month(last: pd.Timestamp) -> int:
    """Approximate trading days left in `last`'s month after `last` (US federal holidays)."""
    from pandas.tseries.holiday import USFederalHolidayCalendar
    from pandas.tseries.offsets import CustomBusinessDay
    cbd = CustomBusinessDay(calendar=USFederalHolidayCalendar())
    end = last + pd.offsets.MonthEnd(0)
    return len(pd.date_range(last + pd.Timedelta(days=1), end, freq=cbd)) if end > last else 0


def days_to_month_end(index: pd.DatetimeIndex) -> pd.Series:
    """Trading days remaining in the month AFTER each date (0 = last trading day).
    The final, possibly incomplete month is completed with a holiday calendar so live
    signals don't treat 'today' as month-end."""
    s = pd.Series(1, index=index)
    after = s.groupby(index.to_period("M")).cumcount(ascending=False)
    if len(index):
        last = index[-1]
        same = index.to_period("M") == last.to_period("M")
        after[same] += _future_bdays_in_month(last)
    return after


def month_end_mask(index: pd.DatetimeIndex) -> pd.Series:
    """True on the last trading day of each month."""
    return days_to_month_end(index) == 0
