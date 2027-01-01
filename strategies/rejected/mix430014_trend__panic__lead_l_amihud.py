"""Backlog idea #430014 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix371149_trend_and_vol; ix372962_panic_state_momentum; g_lead_lqd_20_tqqq_ief; ix371163_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430014
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix371149_trend_and_vol; ix372962_panic_state_momentum; g_lead_lqd_20_tqqq_ief; ix371163_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "SHY", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "LQD", "TQQQ", "IEF", "UPRO"]
    trade_symbols = ["SPY", "SHY", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'SHY', 'GLD', 'XLK'], 'params': {'on': 'SPY', 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'trend': 300, 'n': 20, 'long_n': 504}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'panic_state_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'market': 'QQQ', 'safe': 'GLD', 'bear_n': 252, 'bear_thr': -0.05, 'vol_n': 21, 'vol_q': 0.5, 'lookback': 1260, 'mom_n': 252, 'skip': 0, 'top_k': 1, 'panic_mode': 'off', 'rev_n': 302, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'IEF', 'QQQ', 'UPRO', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 5, 'lookback': 504, 'q': 0.875, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': ['breakeven'], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': True}
    overlays = []
