"""Backlog idea #428327 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix367584_volume_reversal; ix369339_amihud_regime; g_lead_lqd_20_qld_ief; g_sma_tqqq_50_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428327
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix367584_volume_reversal; ix369339_amihud_regime; g_lead_lqd_20_qld_ief; g_sma_tqqq_50_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QLD", "IEF", "IWM", "SMH", "GLD", "LQD", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'QLD', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'IEF', 'k': 1, 'vol_n': 62, 'hi': 2.0, 'lo': 0.7, 'move': 0.0, 'mode': 'filter', 'hold': 10, 'trend': 50, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 42, 'lookback': 121, 'q': 0.48, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
