"""Backlog idea #428315 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix369317_wf_model; g_breadth_industries_200_50_tqqq_ief; ix369444_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428315
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix369317_wf_model; g_breadth_industries_200_50_tqqq_ief; ix369444_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "SHY", "QLD"]
    trade_symbols = ["XLK", "TQQQ", "IEF", "QLD", "SHY"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'lda', 'thr': 0.44, 'refit': 94, 'min_train': 400}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.525, 'trend': 250, 'freq': 'W'}, 'overlays': ['crash_vol', 'breakeven'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
