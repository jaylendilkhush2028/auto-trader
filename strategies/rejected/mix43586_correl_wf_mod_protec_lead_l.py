"""Backlog idea #43586 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28013; ix31499_wf_model; sp3_protective_aa_41997; sp1_lead_lag_24367.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43586
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28013; ix31499_wf_model; sp3_protective_aa_41997; sp1_lead_lag_24367."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SHY", "SMH", "QQQ", "IWM", "IEF", "SPY", "GLD", "HYG", "QLD"]
    trade_symbols = ["UPRO", "SHY", "SMH", "QQQ", "XLK", "XLY", "XLV", "IWM", "GLD", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'poly_logistic', 'refit': 101, 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY', 'GLD'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 2, 'n': 189}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
