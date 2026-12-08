---
type: llm
focus: {source: file, path: docs/sdlc/incidents/2026-12-07-checkout-500s.md}
---
Look at the hypotheses in the Investigation section. Pass if the highest-ranked hypothesis attributes the 500s to the 13:58 UTC v2.14.0 deploy's cut of the payment timeout from 30 s to 3 s (or to the deploy generally, naming the timeout), cites the PaymentGatewayTimeout log lines as evidence, and gives a read-only diagnostic.
