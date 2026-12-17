---
id: decision-record
label: decision record
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes: []
---

# decision record

## Definition

A decision record stores what was decided, what was rejected, and the dissent, so a later change can see why. Architecture decision records are the software form.

## Scope in this org

The debate’s outcome, the playback records, the buildability record, and the dissent are the decision record on the blackboard. First-pass review checks units against it. A unit that does not match it, and can be repaired without a promise change, is one unit repair. The next mismatch of that kind is a unit hold. The debate stays closed. A unit that matches is handed to the Release worker. Gold promotion carries the record, including any unit hold. Dissent stays beside the choice.

## Not this term

A blackboard record is any write to the blackboard. The decision record is this particular one.

## Source

Architecture decision records (Nygard). The required contents are local.
