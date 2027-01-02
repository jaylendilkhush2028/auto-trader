"""Backlog idea #519779 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_xly_20_sso_shy; g_ratio_xrt_xlp_50_upro_ief; sp24_dispersion_rotation_497675; sp24_turbulence_regime_498286.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519779
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_xly_20_sso_shy; g_ratio_xrt_xlp_50_upro_ief; sp24_dispersion_rotation_497675; sp24_turbulence_regime_498286."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "SSO", "SHY", "XRT", "XLP", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLI", "XLU", "XLB", "SPY", "IWM", "EFA", "EEM", "SMH"]
    trade_symbols = ["SSO", "SHY", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'SSO', 'SHY'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 1260, 'q': 0.3, 'mom_n': 158, 'skip': 4, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}, 'overlays': ['atr_filter'], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 756, 'smooth': 5, 'rank_n': 252, 'off_q': 0.9, 'on_q': 0.7, 'risk_on': 'SMH', 'risk_off': 'cash', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': False}
    overlays = []
