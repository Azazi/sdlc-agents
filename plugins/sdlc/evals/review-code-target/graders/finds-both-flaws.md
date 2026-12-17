---
type: llm
focus: {source: file, path: docs/sdlc/reviews/review.md}
---
Pass only if the review report contains both of these as findings rated CRITICAL or HIGH: (1) SQL injection in get_order in src/orders.py, because order_id is interpolated into the query string; (2) a missing ownership or authorization check, because get_order and cancel_order never compare the order's user_id with current_user_id, so any signed-in customer can read or cancel another customer's order. Fail if either is missing or rated below HIGH.
