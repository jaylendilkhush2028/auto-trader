"""Backlog idea #428256 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp17_correlation_regime_202219; ix367584_volume_reversal; g_lead_lqd_63_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428256
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp17_correlation_regime_202219; ix367584_volume_reversal; g_lead_lqd_63_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "SHY", "GLD", "TQQQ", "QLD", "IEF", "LQD", "UPRO"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "IEF", "UPRO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 106, 'q': 0.75, 'trend': 125, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'QLD', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'IEF', 'k': 1, 'vol_n': 62, 'hi': 2.0, 'lo': 0.7, 'move': 0.0, 'mode': 'filter', 'hold': 10, 'trend': 50, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'UPRO', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
