"""Backlog idea #405287 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo403511_mix401871_ratio__correl and net139801_sp7_ibs_reversion_71222_x_sp7_lead_lag_71424 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.98.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 405287
    family = "blend"
    description = "Equal-risk blend of evo403511_mix401871_ratio__correl and net139801_sp7_ibs_reversion_71222_x_sp7_lead_lag_71424 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.98."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "TQQQ", "UPRO", "SPY", "SMH", "QLD", "HYG", "SHY"]
    trade_symbols = ["QQQ", "TLT", "TQQQ", "IEF", "QLD", "XLK"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 162, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD', 'SPY'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'SMH'], 'params': {'leader': 'HYG', 'n': 75, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
