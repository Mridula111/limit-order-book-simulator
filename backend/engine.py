from collections import defaultdict, deque


class LimitOrderBook:
    def __init__(self):
        self.bids = defaultdict(deque)
        self.asks = defaultdict(deque)
        self.trades = []
        self.order_id_counter = 1

    def add_order(self, side: str, price: float, quantity: int):
        order = {
            "id": self.order_id_counter,
            "side": side.lower(),
            "price": float(price),
            "qty": int(quantity),
        }
        self.order_id_counter += 1

        if order["side"] == "buy":
            self._match_buy(order)
            if order["qty"] > 0:
                self.bids[order["price"]].append(order)
        elif order["side"] == "sell":
            self._match_sell(order)
            if order["qty"] > 0:
                self.asks[order["price"]].append(order)
        return order

    def _match_buy(self, buy_order):
        while buy_order["qty"] > 0 and self.asks:
            best_ask = min(self.asks.keys())
            if buy_order["price"] < best_ask:
                break
            queue = self.asks[best_ask]
            while buy_order["qty"] > 0 and queue:
                sell_order = queue[0]
                traded_qty = min(buy_order["qty"], sell_order["qty"])
                self.trades.insert(0, {
                    "price": best_ask,
                    "qty": traded_qty,
                    "side": "buy",
                })
                buy_order["qty"] -= traded_qty
                sell_order["qty"] -= traded_qty
                if sell_order["qty"] == 0:
                    queue.popleft()
            if not queue:
                del self.asks[best_ask]

    def _match_sell(self, sell_order):
        while sell_order["qty"] > 0 and self.bids:
            best_bid = max(self.bids.keys())
            if sell_order["price"] > best_bid:
                break
            queue = self.bids[best_bid]
            while sell_order["qty"] > 0 and queue:
                buy_order = queue[0]
                traded_qty = min(sell_order["qty"], buy_order["qty"])
                self.trades.insert(0, {
                    "price": best_bid,
                    "qty": traded_qty,
                    "side": "sell",
                })
                sell_order["qty"] -= traded_qty
                buy_order["qty"] -= traded_qty
                if buy_order["qty"] == 0:
                    queue.popleft()
            if not queue:
                del self.bids[best_bid]

    def get_snapshot(self):
        asks = [
            {"price": p, "qty": sum(o["qty"] for o in self.asks[p])}
            for p in sorted(self.asks.keys(), reverse=True)
        ]
        bids = [
            {"price": p, "qty": sum(o["qty"] for o in self.bids[p])}
            for p in sorted(self.bids.keys(), reverse=True)
        ]
        return {"asks": asks, "bids": bids, "trades": self.trades[:20]}