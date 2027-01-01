"""Backlog idea #428229 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_lead_lqd_20_qld_ief; sp14_correlation_regime_166957; ix369417_oil_shock_regime; ix369345_panic_state_momentum.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428229
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_lead_lqd_20_qld_ief; sp14_correlation_regime_166957; ix369417_oil_shock_regime; ix369345_panic_state_momentum."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY", "TQQQ", "USO", "QQQ"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 162, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'oil_shock_regime', 'symbols': ['USO', 'QLD'], 'params': {'oil': 'USO', 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 63, 'skip': 0, 'signal': 'ret', 'thr': 0.0625, 'lookback': 756, 'scale': False, 'trend': 0, 'freq': 'M'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD']}, {'family': 'panic_state_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'market': 'QQQ', 'safe': 'SHY', 'bear_n': 504, 'bear_thr': -0.1, 'vol_n': 63, 'vol_q': 0.625, 'lookback': 1260, 'mom_n': 189, 'skip': 0, 'top_k': 3, 'panic_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}], 'risk_parity': True}
    overlays = []
