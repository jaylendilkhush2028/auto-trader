"""Backlog idea #428291 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix367706_correlation_regime; g_ratio_smh_spy_200_tqqq_ief; ix369377_stock_bond_corr_regime; ix371092_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428291
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix367706_correlation_regime; g_ratio_smh_spy_200_tqqq_ief; ix369377_stock_bond_corr_regime; ix371092_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "SMH", "TQQQ", "IEF", "TLT", "IWM", "UPRO"]
    trade_symbols = ["QQQ", "TQQQ", "IEF", "XLK", "TLT", "SMH", "UPRO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 38, 'lookback': 189, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 6, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'UPRO'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 42, 'lookback': 315, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 3}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO']}], 'risk_parity': False}
    overlays = []
