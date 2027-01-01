"""Backlog idea #428159 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_188374; ix358623_breadth_scaled; ix358784_volume_reversal | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428159
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_188374; ix358623_breadth_scaled; ix358784_volume_reversal | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "XLK", "IEF", "QQQ", "SMH", "SHY", "SPY"]
    trade_symbols = ["TQQQ", "XLK", "IEF", "SMH", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_scaled', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'XLK', 'IEF'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 160, 'target': 'XLK', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'SMH', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'SMH', 'risk_off': 'SHY', 'k': 5, 'vol_n': 100, 'hi': 1.5, 'lo': 0.8, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 50, 'freq': 'D'}, 'overlays': ['breakeven'], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
