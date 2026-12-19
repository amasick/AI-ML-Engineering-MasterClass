"""Class 6 lab · TiffinBox order summary.
Run from the course folder:  python Class-06-*/code/order_summary.py"""
import json, collections
from dataclasses import dataclass, field
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "_shared" / "tiffinbox" / "orders.json"

@dataclass
class Order:
    order_id: str
    city: str
    status: str
    total_inr: int
    promised_min: int
    actual_min: int | None
    items: list = field(default_factory=list)

    def delay(self) -> int:
        """Minutes late (0 if on time or not delivered yet)."""
        if self.actual_min is None:
            return 0
        return max(0, self.actual_min - self.promised_min)

def load_orders(path: Path) -> list[Order]:
    raw = json.loads(path.read_text())
    return [Order(o["order_id"], o["city"], o["status"], o["total_inr"],
                  o["promised_min"], o.get("actual_min"), o.get("items", [])) for o in raw]

class ChatSession:
    """Keeps the conversation we will send to an LLM in Class 7."""
    def __init__(self, system: str):
        self.history = [{"role": "system", "content": system}]
    def add(self, role: str, content: str) -> None:
        self.history.append({"role": role, "content": content})
    def approx_tokens(self) -> int:
        return sum(len(m["content"]) for m in self.history) // 4   # ≈ 4 characters per token

def summarise(orders: list[Order], *, top: int = 3) -> dict:
    late = [o for o in orders if o.status == "late"]
    dishes = collections.Counter(i["name"] for o in orders for i in o.items)
    return {
        "orders": len(orders),
        "by_status": dict(collections.Counter(o.status for o in orders).most_common()),
        "late": len(late),
        "avg_delay_min": round(sum(o.delay() for o in late) / len(late), 1) if late else 0,
        "worst_city": collections.Counter(o.city for o in late).most_common(1)[0],
        "revenue_inr": sum(o.total_inr for o in orders if o.status != "cancelled"),
        "top_dishes": dishes.most_common(top),
    }

if __name__ == "__main__":
    orders = load_orders(DATA)
    s = summarise(orders)
    for k, v in s.items():
        print(f"{k:14s} {v}")
    chat = ChatSession("You are TiffinBox's ops assistant. Be brief.")
    chat.add("user", f"Summarise today's delivery problems: {s['late']} late orders, "
                     f"average {s['avg_delay_min']} min late, worst city {s['worst_city'][0]}.")
    print("messages:", len(chat.history), "| approx tokens:", chat.approx_tokens())
