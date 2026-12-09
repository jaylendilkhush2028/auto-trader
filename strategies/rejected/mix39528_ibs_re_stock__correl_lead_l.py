"""Backlog idea #39528 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ibs_smh_0p2_0p8_10_0; sp2_stock_bond_corr_regime_33021; sp1_correlation_regime_28792; evo16740_c5_ov_kelly_g_lead_hyg_40_qqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39528
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ibs_smh_0p2_0p8_10_0; sp2_stock_bond_corr_regime_33021; sp1_correlation_regime_28792; evo16740_c5_ov_kelly_g_lead_hyg_40_qqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLK", "TLT", "SPY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "HYG", "QQQ"]
    trade_symbols = ["SMH", "TLT", "TQQQ", "IEF", "QQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 29, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 30, 'lookback': 126, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
