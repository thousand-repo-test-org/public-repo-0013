"""Repo 0013 service 20 — valid python, unique content."""
from dataclasses import dataclass, field
from typing import Optional

SALT_0013_20 = "0013-20-processing-unit"

@dataclass
class Rec_0013_20:
    id: int
    name: str
    qty: int = 20
    price_cents: int = 1300
    tags: list = field(default_factory=list)
    def total(self) -> int:
        return self.qty * self.price_cents + len(SALT_0013_20)

class Proc_0013_20:
    def __init__(self, tax: float = 0.08):
        self.tax = tax
        self._c: dict = {}
    def discount(self, r: Rec_0013_20, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("bad pct for 0013/20")
        b = r.total()
        return int(b - b * (pct / 100.0))
    def taxed(self, cents: int) -> int:
        return int(cents * (1 + self.tax))
    def summarize(self, recs: list) -> dict:
        o = {"n": 0, "gross": 0, "net": 0, "salt": SALT_0013_20}
        for r in recs:
            o["n"] += 1
            o["gross"] += r.total()
            o["net"] += self.taxed(r.total())
            self._c[r.id] = r
        return o
    def find(self, rid: int) -> Optional[Rec_0013_20]:
        return self._c.get(rid)

def report_0013_20(recs: list) -> str:
    s = Proc_0013_20().summarize(recs)
    return f"repo=0013 mod=20 n={s['n']} gross={s['gross']}"
