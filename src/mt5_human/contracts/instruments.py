"""Neutral boundary schemas for instrument specifications and broker constraints.

Owns source-labelled instrument facts, canonical instrument and metadata
revisions, explicit units, source identity/revision, observation or
configuration time, authority/verification state, and explicit unknown,
partial, stale, conflicting and unavailable field states. USER_CONFIGURED,
VISUALLY_OBSERVED and EXTERNALLY_APPROVED evidence must remain distinguishable;
a Contract transports these facts but does not promote or verify them.
Domain owns instrument invariants and cross-model compatibility. No broker
SDK, login, account data, hidden terminal channel or order operation belongs
here.
"""
