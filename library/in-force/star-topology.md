---
id: star-topology
label: star topology
status: in-force
aliases:
  - Single point of contact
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

The support term list names Single point of contact. That bullet is recorded in `library/support/recognized/tiers.md`. It does not define a second center. Lookup opens this file. Askers with a question or a templated request enter through the support queue. The administration supervisor is the center of the support star. This Supervisor remains the center of the product star. One door does not merge the two supervisors and does not create one incident commander. Cross-team speech stays a handoff packet or a provision request between the two centers.

The query plane is the door that states a governed number. A dispute about that number enters as a new support ticket. The natural-language agent does not write a handoff packet and does not open the ticket.

## Not this term

Broadcast is a one-to-many status message during an incident. It does not make the topology a mesh. Hub is a Data Vault table of business keys. This org does not call the Supervisor a hub. The glossary is `library/data-eng/recognized/data-vault.md`. The retired label single source of truth is the metric store or the blackboard. It is not this door. The file is `library/retired-labels.md`.

## Source

Graph vocabulary for networks, applied to agent teams. Graph texts call the center of a star a hub. This org calls that place the center. The center is the Supervisor.
