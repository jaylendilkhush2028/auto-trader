"""Backlog idea #500709 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: evo489763_evo487969_evo485759_ix481727_dollar_cycl; ix481785_ibs_reversion; g_bscaled_multi_200_upro_ief | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500709
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: evo489763_evo487969_evo485759_ix481727_dollar_cycl; ix481785_ibs_reversion; g_bscaled_multi_200_upro_ief | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UUP", "SMH", "IEF", "SPY", "TQQQ", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "UPRO"]
    trade_symbols = ["SMH", "IEF", "TQQQ", "UPRO"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 303, 'signal': 'pct', 'thr': 0.075, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
