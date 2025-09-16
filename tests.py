from models import Session, Mutation
from typing import List

class TestCase:
  sessions: List[Session]

test_cases = [
  TestCase(
    sessions=[
      Session(
        correct=True,
        mutations=[
          Mutation(
            action="UPDATE",
            table_name="products",
            data={"id": 1, "price": 100, "status": "active", "category": "A"},
            diffs={"price": {"old": 50, "new": 100}},
            action_timestamp=1000,
            primary_key_value={"id": 1}
          ),
          Mutation(
            action="UPDATE",
            table_name="products",
            data={"id": 1, "price": 150, "status": "inactive", "category": "A"},
            diffs={"price": {"old": 100, "new": 150}, "status": {"old": "active", "new": "inactive"}},
            action_timestamp=2000,
            primary_key_value={"id": 1}
          ),
          Mutation(
            action="UPDATE",
            table_name="products",
            data={"id": 1, "price": 120, "status": "inactive", "category": "B"},
            diffs={"price": {"old": 150, "new": 120}, "category": {"old": "A", "new": "B"}},
            action_timestamp=3000,
            primary_key_value={"id": 1}
          )
        ]
      ),
    ]
  )
]

