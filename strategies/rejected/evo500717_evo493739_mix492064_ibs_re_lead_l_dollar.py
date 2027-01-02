"""Backlog idea #500717 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix432901_ibs_reversion; g_lead_hyg_20_upro_ief; evo489764_evo487969_evo485759_ix481727_dollar_cycl | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500717
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix432901_ibs_reversion; g_lead_hyg_20_upro_ief; evo489764_evo487969_evo485759_ix481727_dollar_cycl | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "UPRO", "IEF", "UUP", "SMH", "SPY"]
    trade_symbols = ["TQQQ", "UPRO", "IEF", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.99, 'max_hold': 13, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 303, 'signal': 'pct', 'thr': 0.225, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
