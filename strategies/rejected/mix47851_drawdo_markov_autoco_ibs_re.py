"""Backlog idea #47851 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ddc_qld_15_20; sp1_markov_chain_25269; sp3_autocorr_switch_43076; sp1_ibs_reversion_18657.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47851
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ddc_qld_15_20; sp1_markov_chain_25269; sp3_autocorr_switch_43076; sp1_ibs_reversion_18657."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "SMH", "DIA", "SHY", "UPRO"]
    trade_symbols = ["QLD", "SMH", "SHY", "UPRO"]
    params = {'parts': [{'family': 'drawdown_control', 'symbols': ['QLD'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'markov_chain', 'symbols': ['SMH'], 'params': {'thr': 0.44, 'window': 1000}, 'overlays': [], 'trade_symbols': None}, {'family': 'autocorr_switch', 'symbols': ['DIA', 'SMH', 'SHY'], 'params': {'anchor': 'DIA', 'risk_on': 'SMH', 'risk_off': 'SHY', 'stat': 'vr', 'n': 42, 'band': 0.02, 'trend_n': 100, 'rev_n': 1, 'neutral': 'on', 'freq': 'W', 'k': 2}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.25, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
