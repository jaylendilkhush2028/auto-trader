"""Backlog idea #428244 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix369476_correlation_regime; ix369440_amihud_regime; ix369323_volume_reversal; ix367598_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428244
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix369476_correlation_regime; ix369440_amihud_regime; ix369323_volume_reversal; ix367598_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "QQQ", "IWM", "SMH", "GLD", "QLD", "TLT"]
    trade_symbols = ["QQQ", "SHY", "SMH", "IEF", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'SHY', 'QQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 19, 'lookback': 252, 'q': 0.75, 'trend': 125, 'freq': 'D'}, 'overlays': ['breakeven'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 25, 'lookback': 315, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['kelly', 'crash_vol', 'scale_out'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'QLD', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'SHY', 'k': 5, 'vol_n': 200, 'hi': 1.5, 'lo': 0.64, 'move': 0.02, 'mode': 'filter', 'hold': 5, 'trend': 200, 'freq': 'D'}, 'overlays': ['atr_filter'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SHY', 'IEF', 'SPY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
