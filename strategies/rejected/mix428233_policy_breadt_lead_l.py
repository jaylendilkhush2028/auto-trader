"""Backlog idea #428233 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix367579_policy_stance_regime; g_breadth_multi_200_50_tqqq_ief; g_lead_lqd_63_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428233
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix367579_policy_stance_regime; g_breadth_multi_200_50_tqqq_ief; g_lead_lqd_63_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SHY", "BIL", "IEF", "QLD", "GLD", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "TLT", "TQQQ", "LQD"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QLD', 'GLD'], 'params': {'gauge': 'both', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 63, 'signal': 'pct', 'thr': 0.4, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
