"""Backlog idea #428374 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix369345_panic_state_momentum; g_sma_tqqq_200_d; ix367744_ratio_regime; g_lead_hyg_20_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428374
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix369345_panic_state_momentum; g_sma_tqqq_200_d; ix367744_ratio_regime; g_lead_hyg_20_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "TQQQ", "EEM", "IEF", "SHY", "SMH", "TLT", "HYG", "QLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SMH", "TLT", "QLD", "IEF"]
    params = {'parts': [{'family': 'panic_state_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'market': 'QQQ', 'safe': 'SHY', 'bear_n': 504, 'bear_thr': -0.1, 'vol_n': 63, 'vol_q': 0.625, 'lookback': 1260, 'mom_n': 189, 'skip': 0, 'top_k': 3, 'panic_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF', 'SHY', 'SMH', 'TLT'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 131, 'risk_on': ['SMH'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
