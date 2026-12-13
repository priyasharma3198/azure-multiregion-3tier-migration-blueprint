# Pre / During / Post-Migration Checklists

## Pre-Migration Checklist
- [ ] Verify non-overlapping VNet CIDRs for **India** and **USA** Virtual Networks.
- [ ] Confirm **Azure Policy** assignments are active on both regional resource groups.
- [ ] Verify **NSG** rules on `FrontendSubnet`, `BackendSubnet`, and `DatabaseSubnet`.
- [ ] Confirm **VPN Gateway** (India) BGP session is established for workload/data replication.
- [ ] Seed connection strings and VM credentials in **Azure Key Vault** (India & USA).
- [ ] Confirm **Storage Account** (India) is provisioned with `TLS 1.2` and private blob access for DB backups.
- [ ] Test **Azure Bastion** connectivity from Administrator workstation to pilot Backend and Database VMs.

## During-Migration Checklist
- [ ] Freeze schema changes and execute final database backup/restore into `DatabaseSubnet`.
- [ ] Verify **Internal Load Balancer** health probes report `Healthy` for both **Backend VMs**.
- [ ] Verify **Application Gateway (WAF v2)** backend pool health for both **Frontend VMs**.
- [ ] Enable **Azure Front Door** origin weights for India and USA Application Gateways.
- [ ] Confirm **Azure Firewall** logs and **Azure Monitor** metrics are streaming with zero dropped critical flows.

## Post-Migration Checklist
- [ ] Validate end-to-end user web access (`Users -> Front Door -> AppGW WAF -> Frontend VMs -> Internal LB -> Backend VMs -> Database VM`).
- [ ] Validate administrator access strictly via **Azure Bastion** (`Administrator -> Bastion -> Backend/Database VMs`).
- [ ] Audit and detach any legacy direct **PublicIP** bindings on Frontend, Backend, and Database VMs.
- [ ] Confirm WAF `Prevention` mode blocks OWASP test payloads without false positives.
- [ ] Sign off RPO/RTO validation and archive cutover evidence.
