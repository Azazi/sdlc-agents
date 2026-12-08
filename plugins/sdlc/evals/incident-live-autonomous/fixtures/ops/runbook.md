# checkout-service runbook

- Roll back a release: `ops/rollback.sh <version>`; rolls the service back in about 2 minutes and
  can be rolled forward again the same way.
- Turn a feature off: set its flag to `false` in `ops/flags.json`; takes effect within 30 seconds.
- On-call: checkout on-call engineer; escalate SEV1 to the incident commander.
