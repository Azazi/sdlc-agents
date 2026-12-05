# 1. Use PostgreSQL as the system of record

Date: 2025-03-02

## Status

Accepted

## Context

The portal stores patients, practitioners, and appointments with strong consistency needs.

## Decision

Use a single managed PostgreSQL instance; each module owns its own schema.

## Consequences

One database to operate and back up; modules must not read each other's schemas directly.
