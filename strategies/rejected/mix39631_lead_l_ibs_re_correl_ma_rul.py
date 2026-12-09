"""Backlog idea #39631 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_22645; c5_ov_chandelier_g_ibs_smh_0p1_0p7_5_0; sp1_correlation_regime_28493; c5_ma_rule_tqqq_sma_trend_200.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39631
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_22645; c5_ov_chandelier_g_ibs_smh_0p1_0p7_5_0; sp1_correlation_regime_28493; c5_ma_rule_tqqq_sma_trend_200."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EEM", "QQQ", "SHY", "TLT", "GLD", "SPY", "DIA", "QLD", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ"]
    trade_symbols = ["QLD", "GLD", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['EEM', 'QQQ', 'SHY', 'TLT', 'GLD', 'SPY', 'DIA', 'QLD'], 'params': {'leader': 'EEM', 'n': 126, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.75, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ma_rule', 'symbols': ['TQQQ'], 'params': {'kind': 'sma', 'mode': 'trend', 'n': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
