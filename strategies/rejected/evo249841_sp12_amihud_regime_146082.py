"""Backlog idea #249841 (blend). Generated from research/backlog.jsonl.

amihud_regime | sprint 12 (market_illiquidity) variation: fast 5 -> 10; add overlay crash_vol; SMH -> QQQ | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight).
Why it might work: a nearby setting of a market illiquidity rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 249841
    family = "blend"
    description = "amihud_regime | sprint 12 (market_illiquidity) variation: fast 5 -> 10; add overlay crash_vol; SMH -> QQQ | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight)."
    source = "Sprint 12 variation of tested idea lap_0fbfbdb4a7e6_amihud_regime (rule: amihud_regime)"
    symbols = ["IWM", "SMH", "GLD", "SPY", "QQQ", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "HYG"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'SPY', 'QQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['atr_size', 'crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
