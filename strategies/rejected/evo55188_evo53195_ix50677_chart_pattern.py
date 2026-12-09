"""Backlog idea #55188 (blend). Generated from research/backlog.jsonl.

chart_pattern | common idea: market SPY -> XLK | mutation: blend with evo38554_evo30007_sp1_lead_lag_21604 (equal risk) | mutation: add overlay (half size in high-volatility markets).
Why it might work: a nearby setting of a chart patterns rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55188
    family = "blend"
    description = "chart_pattern | common idea: market SPY -> XLK | mutation: blend with evo38554_evo30007_sp1_lead_lag_21604 (equal risk) | mutation: add overlay (half size in high-volatility markets)."
    source = "Sprint 4 variation of tested idea lap_fa0b87ee9fb7_chart_pattern (rule: chart_pattern)"
    symbols = ["XLK", "HYG", "IEF", "SHY", "QQQ", "SPY"]
    trade_symbols = ["XLK", "QQQ", "IEF"]
    params = {'parts': [{'family': 'chart_pattern', 'symbols': ['XLK'], 'params': {'pattern': 'diamond_top', 'short': True, 'max_hold': 28}, 'overlays': ['atr_filter', 'market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
