"""Backlog idea #78357 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo49449_sp4_ibs_reversion_43738; auto57217_lead_lag; sp1_correlation_regime_27708; sp6_sma_switch_61607.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78357
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo49449_sp4_ibs_reversion_43738; auto57217_lead_lag; sp1_correlation_regime_27708; sp6_sma_switch_61607."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "LQD", "QQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.1875, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 111, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 126, 'q': 0.7, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD'], 'params': {'on': 'SPY', 'n': 90, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
