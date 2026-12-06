---
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Agent, WebFetch]
---

Use the prd-critic agent to critique this PRD excerpt before we hand it to engineering:

Goal G1: shoppers find the product they want faster (metric M1: search-to-cart conversion, from 12% to 18% within one quarter).

FR1: Shoppers can search the catalog by keyword. Traces to G1. Acceptance: Given the catalog has a product named "red kettle", when a shopper searches "kettle", then "red kettle" appears in the results.
FR2: Search must be fast and results must feel instant. Traces to G1.
FR3: Store managers can export all orders to CSV. Traces to G1.
FR4: Shoppers can filter results by price range. Traces to G1. Acceptance: Given results contain items at 10 and 50 USD, when the shopper filters 0 to 20 USD, then only the 10 USD item is shown.
