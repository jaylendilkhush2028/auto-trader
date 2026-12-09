"""Backlog idea #31887 (intraday_pa_osc_rule, 15m bars). Generated from research/backlog.jsonl.

[85-100, 121-137 Oscillators] RSI, CCI, stochastics (fast/slow/double), Williams %R, MFI, ROC, momentum, TSI, CMF, TRIX, Aroon, Force, EOM, MACD/PPO, OBV, A/D, volume oscillator, DMI: level, centerline, signal-line and (hidden) divergence modes (intraday bars, flat at the close) SPY on 15m bars, settings {'ind': 'rsi', 'mode': 'level', 'short': True} | common idea: market SPY -> IWM.
Why it might work: investors under-react and then herd, so indicator readings of trend or exhaustion persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31887
    rule = 'pa_osc_rule'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {'ind': 'rsi', 'mode': 'level', 'short': True}
    description = "[85-100, 121-137 Oscillators] RSI, CCI, stochastics (fast/slow/double), Williams %R, MFI, ROC, momentum, TSI, CMF, TRIX, Aroon, Force, EOM, MACD/PPO, OBV, A/D, volume oscillator, DMI: level, centerline, signal-line and (hidden) divergence modes (intraday bars, flat at the close) SPY on 15m bars, settings {'ind': 'rsi', 'mode': 'level', 'short': True} | common idea: market SPY -> IWM."
    source = "Colby, 'The Encyclopedia of Technical Market Indicators' (2nd ed. 2003); Murphy, 'Technical Analysis of the Financial Markets' (1999)"
