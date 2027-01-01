"""Backlog idea #371130 (cycle_state_momentum). Generated from research/backlog.jsonl.

Split the market into bull / correction / bear / rebound states from a slow and a fast trend signal, and pick how much stock to hold in each state (fixed in-between amounts, or learned from past data) | slight adjustment: bear 0.25 -> 0.2.
Why it might work: plain trend rules lose most at turning points (late out at tops, late back in after crashes); treating corrections and rebounds as their own states cut that loss and raised Sharpe out of sample.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371130
    family = "cycle_state_momentum"
    description = "Split the market into bull / correction / bear / rebound states from a slow and a fast trend signal, and pick how much stock to hold in each state (fixed in-between amounts, or learned from past data) | slight adjustment: bear 0.25 -> 0.2."
    source = "Goulding, Harvey & Mazzoleni, 'Momentum turning points' (Journal of Financial Economics 149(3), 2023); Garg, Goulding, Harvey & Mazzoleni, 'Breaking bad trends' (Financial Analysts Journal 2021) https://econpapers.repec.org/RePEc:eee:jfinec:v:149:y:2023:i:3:p:378-406"
    symbols = ["SPY", "SMH", "SHY"]
    trade_symbols = ["SMH", "SHY"]
    params = {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'SHY', 'slow': 378, 'fast': 21, 'mode': 'learned', 'correction': 0.75, 'rebound': 0.25, 'bear': 0.2, 'window': 1260, 'min_obs': 40, 'freq': 'D'}
    overlays = []
