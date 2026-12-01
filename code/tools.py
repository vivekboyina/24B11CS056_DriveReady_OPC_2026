import csv
import os
import tempfile
from pathlib import Path
from typing import Annotated, Literal

from filelock import FileLock
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

MENU = {"white book": 50, "rule book": 50, "pencil": 5}
HOURS = dict.fromkeys("monday tuesday wednesday thursday friday saturday".split(), "9 am to 8 pm")
HOURS["sunday"] = "10 am to 5 pm"
DATA = Path(__file__).resolve().parent / "data" / "orders.csv"
Item = Literal["white book", "rule book", "pencil"]
Detail = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Quantity = Annotated[int, Field(strict=True, ge=1)]


class Order(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: Detail
    item: Item
    qty: Quantity
    date: Detail


def get_price(item: Item, qty: Quantity = 1) -> int:
    """Return the total in rupees, including every sixth rule book free."""
    free = qty // 6 if item == "rule book" else 0
    return MENU[item] * (qty - free)


def is_open(day: str) -> str:
    """Return opening hours for the named weekday."""
    return HOURS.get(day.strip().lower(), "Please specify a day of the week.")


def save_order(order: Order, order_id: str, change_id: str, previous: str | None, path=DATA):
    """Commit an approved revision atomically; replay of that revision is harmless."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with FileLock(str(path) + ".lock", timeout=5):
        fields = []
        rows = []
        if path.exists() and path.stat().st_size:
            with path.open(newline="", encoding="utf-8-sig") as source:
                reader = csv.DictReader(source)
                fields = list(reader.fieldnames or [])
                if not {"name", "item", "qty", "date", "total"}.issubset(fields):
                    raise ValueError("Unrecognized orders file.")
                rows = list(reader)
        for field in ("name", "item", "qty", "date", "total", "order_id", "change_id"):
            if field not in fields:
                fields.append(field)
        matches = [row for row in rows if row.get("order_id") == order_id]
        if len(matches) > 1:
            raise ValueError("Duplicate order ID.")
        current = matches[0] if matches else {}
        if current.get("change_id") == change_id:
            return
        if current.get("change_id") != previous:
            raise ValueError("Order has changed.")
        current.update(order.model_dump(), total=get_price(order.item, order.qty),
                       order_id=order_id, change_id=change_id)
        if not matches:
            rows.append(current)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="",
                                         dir=path.parent, delete=False) as tmp:
            try:
                writer = csv.DictWriter(tmp, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
                tmp.flush()
                os.fsync(tmp.fileno())
                tmp.close()
                os.replace(tmp.name, path)
            finally:
                Path(tmp.name).unlink(missing_ok=True)
