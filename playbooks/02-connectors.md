# 02 — Connector zone and connectivity planning

Goal: select a supported path to each protected workload without broad network access.

| Review item | Evidence to collect in authorized planning |
|---|---|
| Tenant capability | Supported workflow and component topology for the tenant |
| Zone placement | Target inventory, segmentation review, connector ownership and isolation |
| Supportability | Approved OS, component versions and support status |
| Connectivity | Vendor-required destinations and protocols, approved firewall/proxy rules and test result |
| Trust | Certificate chain, name resolution, time synchronization and change ownership |
| Continuity | Failure domain, maintenance, capacity and escalation |
| Observability | Authorized health, logs, alerts and dependency baseline |

Do not create speculative firewall rules, expose connectors to untrusted networks or bypass TLS verification. Review current vendor instructions for the actual tenant before any implementation. A connector health signal does not establish every target workflow succeeds.

The offline planner matches DEMO zones and abstract ROTATION/SESSION needs. It checks declared connector review status; it never probes a network. Use [connector inventory](../templates/connector-inventory.csv).
