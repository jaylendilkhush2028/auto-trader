"""Backlog idea #431860 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix374803_volume_reversal; g_sma_qld_250_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431860
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix374803_volume_reversal; g_sma_qld_250_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "SMH", "QLD"]
    trade_symbols = ["SMH", "QLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'SMH'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'cash', 'k': 5, 'vol_n': 200, 'hi': 1.75, 'lo': 0.8, 'move': 0.008, 'mode': 'filter', 'hold': 21, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
