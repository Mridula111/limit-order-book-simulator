import { useState, useEffect } from "react";

export default function App() {
  const [book, setBook] = useState({ asks: [], bids: [], trades: [] });
  const [side, setSide] = useState("buy");
  const [price, setPrice] = useState("100");
  const [quantity, setQuantity] = useState("10");

  const fetchBook = async () => {
    const res = await fetch("http://127.0.0.1:8000/book");
    setBook(await res.json());
  };

  useEffect(() => {
    fetchBook();
  }, []);

  const submitOrder = async (e) => {
    e.preventDefault();
    const res = await fetch("http://127.0.0.1:8000/orders", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        side,
        price: parseFloat(price),
        quantity: parseInt(quantity, 10),
      }),
    });
    setBook(await res.json());
  };

  return (
    <div style={{ fontFamily: "monospace", padding: "2rem", background: "#0d1117", color: "#c9d1d9", minHeight: "100vh" }}>
      <h1>Limit Order Book Simulator</h1>

      <form onSubmit={submitOrder} style={{ marginBottom: "2rem", display: "flex", gap: "10px" }}>
        <select value={side} onChange={(e) => setSide(e.target.value)}>
          <option value="buy">BUY</option>
          <option value="sell">SELL</option>
        </select>
        <input type="number" step="0.01" value={price} onChange={(e) => setPrice(e.target.value)} placeholder="Price" required />
        <input type="number" value={quantity} onChange={(e) => setQuantity(e.target.value)} placeholder="Qty" required />
        <button type="submit">Submit Order</button>
      </form>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "2rem" }}>
        <div>
          <h2>Order Book</h2>
          <div style={{ color: "#ff7b72" }}>
            {book.asks.map((a, i) => (
              <div key={i}>ASK | {a.price.toFixed(2)} | Qty: {a.qty}</div>
            ))}
          </div>
          <hr style={{ borderColor: "#30363d" }} />
          <div style={{ color: "#3fb950" }}>
            {book.bids.map((b, i) => (
              <div key={i}>BID | {b.price.toFixed(2)} | Qty: {b.qty}</div>
            ))}
          </div>
        </div>

        <div>
          <h2>Recent Trades</h2>
          {book.trades.map((t, i) => (
            <div key={i}>
              {t.side.toUpperCase()} | {t.qty} @ {t.price.toFixed(2)}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}