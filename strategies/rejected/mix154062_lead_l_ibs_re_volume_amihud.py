"""Backlog idea #154062 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp7_lead_lag_71742; auto57390_ibs_reversion; sp7_volume_reversal_73780; sp6_amihud_regime_66942.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 154062
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp7_lead_lag_71742; auto57390_ibs_reversion; sp7_volume_reversal_73780; sp6_amihud_regime_66942."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "IEF", "TQQQ", "SMH", "UPRO", "TLT"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "TLT", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 7, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['SPY', 'QQQ', 'IEF', 'SMH', 'UPRO', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'k': 5, 'vol_n': 20, 'hi': 1.75, 'lo': 0.8, 'move': 0.01, 'mode': 'filter', 'hold': 5, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.3, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
