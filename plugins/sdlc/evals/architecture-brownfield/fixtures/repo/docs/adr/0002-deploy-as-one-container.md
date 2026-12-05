# 2. Deploy the portal as one container

Date: 2025-03-09

## Status

Accepted

## Context

Two engineers run the portal with no operations staff.

## Decision

Build one container image and deploy it to a managed container platform behind a load balancer.

## Consequences

Simple deployment and rollback; scaling is per whole application.
