# Dual-Region Migration Wave Plan (India & USA)

| Wave | Scope | HLD Components Targeted | Entry Criteria | Exit Criteria |
| :--- | :--- | :--- | :--- | :--- |
| **Wave 0: Foundation & Governance** | Global + India + USA Landing Zones | VNets, 4 Subnets/region, NSGs, Azure Policy, Key Vault, Storage Account, Azure Monitor, Firewall, VPN Gateway | CIDR non-overlap approved (`10.10.0.0/16` India, `10.20.0.0/16` USA) | `terraform apply` green; VPN Gateway tunnel up; Bastion reachable |
| **Wave 1: India Primary 3-Tier Cutover** | India VNet (`FrontendSubnet`, `BackendSubnet`, `DatabaseSubnet`) | 2x Frontend VMs, Internal LB, 2x Backend VMs, Database VM, AppGW WAF | Wave 0 healthy; DB backup staged in Storage Account; secrets in Key Vault | AppGW WAF serving traffic; Bastion admin access verified; VM PublicIPs detached |
| **Wave 2: USA Secondary 3-Tier Expansion** | USA VNet (`FrontendSubnet`, `BackendSubnet`, `DatabaseSubnet`) | 2x Frontend VMs, Internal LB, 2x Backend VMs, Database VM, AppGW WAF, Key Vault | Wave 1 stable for 48h; cross-region DB sync verified | USA AppGW healthy; both regions passing synthetic probes |
| **Wave 3: Global Front Door & Decommission** | Global Edge + Legacy Cleanup | Azure Front Door routing to India & USA AppGWs | Both regional AppGWs pass OWASP WAF smoke tests | 100% user traffic routed via Azure Front Door; legacy endpoints retired |
