"""Backlog idea #301885 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_63_tqqq_shy; sp12_amihud_regime_146796; sp16_policy_stance_regime_192367; sp14_correlation_regime_167538.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 301885
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_63_tqqq_shy; sp12_amihud_regime_146796; sp16_policy_stance_regime_192367; sp14_correlation_regime_167538."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "IWM", "UPRO", "TLT", "QQQ", "BIL", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "TLT", "QQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 250, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'QQQ'], 'params': {'gauge': 'front', 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 189, 'signal': 'pct', 'thr': 0.3, 'lookback': 252, 'scale': True, 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
