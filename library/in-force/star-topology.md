---
id: star-topology
label: star topology
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Communication topology (star, mesh, hierarchical)"
distinguishes:
  - "broadcast"
---

# star topology

## Definition

A communication topology is the allowed pattern of who can message whom. A star has one center. A mesh lets peers message each other. A hierarchy is a tree of managers.

## Scope in this org

The Supervisor is the center of the star. The data product owner is the human leaf, connected by human gates. Seats write the blackboard. They do not peer-message a fix into a published table. Mesh and a peer swarm are recognized alternatives this org does not use for repairs.

## Not this term

Broadcast is a one-to-many status message during an incident. It does not make the topology a mesh. Hub is a Data Vault table of business keys. This org does not call the Supervisor a hub. The glossary is `library/recognized/data-vault.md`.

## Source

Graph vocabulary for networks, applied to agent teams. Graph texts call the center of a star a hub. This org calls that place the center. The center is the Supervisor.
