"""Backlog idea #502505 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: evo493769_auto490023_ibs_reversion; sp24_trend_and_vol_493690; g_lead_lqd_20_sso_shy; sp24_protective_aa_493928 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502505
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: evo493769_auto490023_ibs_reversion; sp24_trend_and_vol_493690; g_lead_lqd_20_sso_shy; sp24_protective_aa_493928 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "XLK", "GLD", "QQQ", "LQD", "SSO", "SHY", "SMH", "XLY", "XLV", "IWM", "IEF"]
    trade_symbols = ["TQQQ", "SPY", "XLK", "GLD", "QQQ", "SSO", "SHY", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.105, 'exit': 0.495, 'max_hold': 13, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 38, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 3, 'protection': 0, 'n': 101}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD']}], 'risk_parity': True}
    overlays = ['market_trend']
