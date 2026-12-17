<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=24,32,45,2&height=160&section=header&text=Azure%203-Tier%20Migration%20Blueprint&fontSize=32&fontAlignY=40&desc=Wave%20Planning%2C%20Decision%20Matrix%2C%20Zero-Downtime%20Cutover%20%26%20Rollback%20Runbook&descFontSize=15&descAlignY=64&font=Outfit" width="100%" alt="Migration Blueprint Banner" />

[![Azure Migration](https://img.shields.io/badge/Azure-Dual--Region_Migration-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](docs/wave-plan.md)
[![Cutover Runbook](https://img.shields.io/badge/Runbook-Cutover_%26_Rollback-EA580C?style=for-the-badge&logo=readthedocs&logoColor=white)](runbooks/cutover-runbook.md)
[![Zero Trust](https://img.shields.io/badge/Admin_Access-Azure_Bastion-0D9488?style=for-the-badge&logo=securityscorecard&logoColor=white)](docs/decision-matrix.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-059669?style=for-the-badge)](LICENSE)

</div>

---

## 💡 What This Project Does (In Simple Words)

Moving a live application to the cloud is high-stakes—if one step happens out of order, users experience downtime or databases fall out of sync. This repository provides a **clear, battle-tested migration playbook** to move a 3-tier app (`Frontend VM` → `Internal Load Balancer` → `Backend VM` → `Database VM`) into the **India & USA Dual-Region Azure Architecture** cleanly, safely, and with a **under-2-minute rollback plan**.

**Why teams rely on this blueprint:**
- **Phased Waves (Wave 0–3):** Never move everything at once—build the foundation first, then India, then USA, then flip live user traffic.
- **PublicIP Cleanup:** Replaces risky legacy VM Public IPs with **Azure Bastion** and **Application Gateway WAF**.
- **Automated Pre-Flight Checks:** Python & PowerShell scripts catch overlapping IP ranges or unhealthy endpoints *before* cutover begins.

---

## 🔄 Migration & Cutover Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Admin as 👨‍🔧 Administrator
    participant Bastion as 🔒 Azure Bastion
    participant VPN as 🔗 India VPN Gateway
    participant DB as 🗄️ Database Subnet (DB VM)
    participant ILB as ⚖️ Internal Load Balancer
    participant AppGW as 🛡️ Regional AppGW (WAF)
    participant AFD as 🌍 Azure Front Door

    VPN->>DB: Wave 0/1 Data Sync via Storage Account
    Admin->>Bastion: Secure Admin Login (No Direct VM PublicIP)
    Bastion->>DB: Verify DB Readiness & Key Vault Secrets
    Bastion->>ILB: Validate Backend VM Health Probe
    AppGW->>AFD: Register Healthy India & USA Origins
    AFD-->>AppGW: Cutover Live User Web Traffic Safely
```

---

## 🗺️ Wave Roadmap At a Glance

| Wave | Focus | Plain-English Outcome |
| :--- | :--- | :--- |
| **Wave 0** | **Landing Zone Foundation** | VNets, 4 Subnets, NSGs, Azure Firewall, Bastion & Azure Policy ready |
| **Wave 1** | **India Primary Region** | VPN Gateway connected, DB synced via Storage Account, 3-tier VMs verified |
| **Wave 2** | **USA Active Region** | Mirror 3-tier stack, Key Vault & App Gateway WAF active in USA |
| **Wave 3** | **Front Door Cutover** | Live traffic shifted smoothly; legacy direct VM PublicIPs removed |

---

## 📂 Repository Structure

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

## 🚀 Quick-Start Commands

```bash
# 1. Validate dual-region HLD cutover configuration (non-overlapping CIDRs, WAF, Bastion)
python scripts/validate_cutover_readiness.py --config config/cutover-targets.json

# 2. Dry-run post-cutover endpoint health check
powershell -ExecutionPolicy Bypass -File scripts/Test-EndpointHealth.ps1 -DryRun
```
