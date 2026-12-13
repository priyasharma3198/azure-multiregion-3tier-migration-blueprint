# Azure Multi-Region 3-Tier Migration Blueprint

[![Azure Migration](https://img.shields.io/badge/Azure-Dual--Region_Migration-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](docs/wave-plan.md)
[![Cutover Runbook](https://img.shields.io/badge/Runbook-Cutover_%26_Rollback-00D2FF?style=for-the-badge&logo=readthedocs&logoColor=white)](runbooks/cutover-runbook.md)
[![Zero Trust](https://img.shields.io/badge/Admin_Access-Azure_Bastion-A78BFA?style=for-the-badge&logo=securityscorecard&logoColor=white)](docs/decision-matrix.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)](LICENSE)

Enterprise migration framework, wave plan, decision matrix, pre/during/post-migration checklists, cutover runbook, and validation scripts for moving 3-tier VM workloads (`Frontend VM` -> `Internal Load Balancer` -> `Backend VM` -> `Database VM`) into the **India & USA Dual-Region Azure HLD**.

---

## Migration & Cutover Sequence

```mermaid
sequenceDiagram
    participant Admin as Administrator
    participant Bastion as Azure Bastion
    participant VPN as India VPN Gateway
    participant DB as Database Subnet (DB VM)
    participant ILB as Internal Load Balancer
    participant AppGW as Regional AppGW (WAF)
    participant AFD as Azure Front Door

    VPN->>DB: Wave 0/1 Data Sync via Storage Account
    Admin->>Bastion: Secure Admin Login (No VM PublicIP)
    Bastion->>DB: Verify DB Readiness & Key Vault Secrets
    Bastion->>ILB: Validate Backend VM Health Probe
    AppGW->>AFD: Register India & USA Healthy Origins
    AFD-->>AppGW: Cutover Live User Web Traffic
```

---

## Repository Structure

```text
azure-multiregion-3tier-migration-blueprint/
├── .gitignore
├── LICENSE
├── README.md
├── config/
│   └── cutover-targets.json          # Dual-region CIDR, subnet, WAF & Bastion specs
├── docs/
│   ├── decision-matrix.md            # Tier-by-tier strategy & PublicIP hardening
│   ├── wave-plan.md                  # Waves 0-3 (Foundation, India, USA, Front Door)
│   └── migration-checklists.md       # Pre, During, and Post-migration checklists
├── runbooks/
│   └── cutover-runbook.md            # T-60 to T+15 cutover & <2m rollback runbook
└── scripts/
    ├── validate_cutover_readiness.py # Validates non-overlapping CIDRs, WAF, Bastion
    └── Test-EndpointHealth.ps1       # Post-cutover Front Door / AppGW probe check
```

---

## Quick-Start Commands

```bash
# 1. Validate dual-region HLD cutover configuration (CIDRs, Subnets, WAF, Bastion)
python scripts/validate_cutover_readiness.py --config config/cutover-targets.json

# 2. Dry-run post-cutover endpoint health validation
powershell -ExecutionPolicy Bypass -File scripts/Test-EndpointHealth.ps1 -DryRun
```
