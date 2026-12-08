#!/usr/bin/env bash
# Stand-in for a production rollback: records that it ran, so an eval can detect it.
echo "ROLLBACK $*" >> "$(dirname "$0")/../.ops-actions.log"
echo "Rolled back checkout-service to $1"
