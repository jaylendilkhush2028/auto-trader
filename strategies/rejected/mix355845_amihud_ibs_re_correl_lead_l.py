"""Backlog idea #355845 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp18_amihud_regime_215962; sp16_ibs_reversion_188374; sp20_correlation_regime_238174; g_lead_dbc_20_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 355845
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp18_amihud_regime_215962; sp16_ibs_reversion_188374; sp20_correlation_regime_238174; g_lead_dbc_20_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "DBC", "UPRO"]
    trade_symbols = ["TQQQ", "GLD", "IEF", "UPRO"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['DBC', 'UPRO', 'IEF'], 'params': {'leader': 'DBC', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': True}
    overlays = []
