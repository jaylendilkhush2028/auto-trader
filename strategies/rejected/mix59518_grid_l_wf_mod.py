"""Backlog idea #59518 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_grid_ladder_36419; sp1_wf_model_27218.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59518
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_grid_ladder_36419; sp1_wf_model_27218."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'grid_ladder', 'symbols': ['TQQQ'], 'params': {'n': 14, 'levels': 6}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['TQQQ'], 'params': {'model': 'random_forest', 'min_train': 250, 'thr': 0.44}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
