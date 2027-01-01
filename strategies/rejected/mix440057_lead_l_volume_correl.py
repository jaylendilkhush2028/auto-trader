"""Backlog idea #440057 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix380102_lead_lag; ix376503_volume_reversal; ix372867_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 440057
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix380102_lead_lag; ix376503_volume_reversal; ix372867_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "IWM", "QLD", "SPY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "UPRO", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IWM', 'QLD', 'SPY'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'k': 2, 'vol_n': 20, 'hi': 1.2, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 126, 'q': 0.8, 'trend': 320, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': False}
    overlays = []
