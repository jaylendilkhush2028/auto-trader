"""Backlog idea #507751 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo461064_ix429360_correlation_regime; auto490096_ibs_reversion; g_lead_lqd_20_sso_ief; sp24_turbulence_regime_498004 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507751
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo461064_ix429360_correlation_regime; auto490096_ibs_reversion; g_lead_lqd_20_sso_ief; sp24_turbulence_regime_498004 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "LQD", "SSO", "SPY", "IWM", "EFA", "EEM"]
    trade_symbols = ["TQQQ", "IEF", "SSO", "QQQ", "XLP"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'QQQ', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 252, 'smooth': 10, 'rank_n': 756, 'off_q': 0.7, 'on_q': 0.5, 'risk_on': 'QQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLP']}], 'risk_parity': False}
    overlays = ['market_trend']
