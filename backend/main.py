from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from engine import LimitOrderBook

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

book = LimitOrderBook()


class OrderRequest(BaseModel):
    side: str
    price: float
    quantity: int


@app.get("/book")
def get_book():
    return book.get_snapshot()


@app.post("/orders")
def place_order(order: OrderRequest):
    book.add_order(order.side, order.price, order.quantity)
    return book.get_snapshot()