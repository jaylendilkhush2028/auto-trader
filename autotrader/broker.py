"""Alpaca broker wrapper. Paper trading only unless every live safety gate is open."""
from __future__ import annotations

import os

from .config import alpaca_keys, settings


class LiveTradingBlocked(RuntimeError):
    pass


def live_allowed() -> bool:
    t = settings()["trading"]
    return (t.get("paper") is False and bool(t.get("live_approved"))
            and os.environ.get("ALPACA_LIVE_CONFIRM") == "I_UNDERSTAND")


class Broker:
    def __init__(self):
        from alpaca.trading.client import TradingClient
        key, secret = alpaca_keys()
        if not (key and secret):
            raise RuntimeError("Alpaca keys missing: set ALPACA_API_KEY and ALPACA_SECRET_KEY")
        paper = not live_allowed()
        self.paper = paper
        self.client = TradingClient(key, secret, paper=paper)

    def account(self) -> dict:
        a = self.client.get_account()
        return {"equity": float(a.equity), "last_equity": float(a.last_equity), "cash": float(a.cash),
                "buying_power": float(a.buying_power), "status": str(a.status),
                "paper": self.paper, "trading_blocked": bool(a.trading_blocked)}

    def positions(self) -> dict[str, dict]:
        return {p.symbol: {"qty": float(p.qty), "market_value": float(p.market_value),
                           "avg_entry": float(p.avg_entry_price), "price": float(p.current_price),
                           "unrealized_pl": float(p.unrealized_pl),
                           "unrealized_plpc": float(p.unrealized_plpc)}
                for p in self.client.get_all_positions()}

    def market_open(self) -> bool:
        return bool(self.client.get_clock().is_open)

    def minutes_to_close(self) -> float | None:
        c = self.client.get_clock()
        if not c.is_open:
            return None
        return (c.next_close - c.timestamp).total_seconds() / 60

    def cancel_all(self) -> None:
        self.client.cancel_orders()

    def flatten(self) -> None:
        self.client.close_all_positions(cancel_orders=True)

    def submit(self, symbol: str, qty: int, tag: str = "autotrader") -> dict:
        from alpaca.trading.enums import OrderSide, TimeInForce
        from alpaca.trading.requests import MarketOrderRequest
        side = OrderSide.BUY if qty > 0 else OrderSide.SELL
        req = MarketOrderRequest(symbol=symbol, qty=abs(int(qty)), side=side,
                                 time_in_force=TimeInForce.DAY)
        o = self.client.submit_order(req)
        return {"id": str(o.id), "symbol": symbol, "qty": int(qty), "side": side.value,
                "status": str(o.status)}

    def recent_orders(self, limit: int = 50) -> list[dict]:
        from alpaca.trading.enums import QueryOrderStatus
        from alpaca.trading.requests import GetOrdersRequest
        orders = self.client.get_orders(GetOrdersRequest(status=QueryOrderStatus.ALL, limit=limit))
        return [{"symbol": o.symbol, "side": o.side.value, "qty": float(o.qty or 0),
                 "filled_avg_price": float(o.filled_avg_price) if o.filled_avg_price else None,
                 "status": o.status.value, "submitted_at": o.submitted_at.isoformat() if o.submitted_at else None}
                for o in orders]
