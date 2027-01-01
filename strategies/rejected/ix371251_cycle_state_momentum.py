"""Backlog idea #371251 (cycle_state_momentum). Generated from research/backlog.jsonl.

Split the market into bull / correction / bear / rebound states from a slow and a fast trend signal, and pick how much stock to hold in each state (fixed in-between amounts, or learned from past data) | slight adjustment: min_obs 60 -> 36; + vol target exit.
Why it might work: plain trend rules lose most at turning points (late out at tops, late back in after crashes); treating corrections and rebounds as their own states cut that loss and raised Sharpe out of sample.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371251
    family = "cycle_state_momentum"
    description = "Split the market into bull / correction / bear / rebound states from a slow and a fast trend signal, and pick how much stock to hold in each state (fixed in-between amounts, or learned from past data) | slight adjustment: min_obs 60 -> 36; + vol target exit."
    source = "Goulding, Harvey & Mazzoleni, 'Momentum turning points' (Journal of Financial Economics 149(3), 2023); Garg, Goulding, Harvey & Mazzoleni, 'Breaking bad trends' (Financial Analysts Journal 2021) https://econpapers.repec.org/RePEc:eee:jfinec:v:149:y:2023:i:3:p:378-406"
    symbols = ["SPY", "QLD", "GLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'GLD', 'slow': 252, 'fast': 5, 'mode': 'fixed', 'correction': 0.5, 'rebound': 1.0, 'bear': 0.25, 'window': 756, 'min_obs': 36, 'freq': 'D'}
    overlays = ['vol_target']
