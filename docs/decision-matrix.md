# Migration Decision Matrix (HLD 3-Tier Multi-Region Workloads)

This matrix governs how each tier and platform component in the **India** and **USA** Virtual Networks is migrated, cut over, and hardened.

| HLD Component / Tier | Current / Legacy State in HLD | Target Azure Pattern | Migration Strategy | Primary Security Control | Cutover Mechanism |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Global Edge** | Single-region / direct DNS | **Azure Front Door** | Green-field edge provisioning | HTTPS + Health Probes | Weighted origin shift (`India` + `USA`) |
| **Regional Ingress** | Direct Frontend exposure | **Application Gateway (WAF v2)** | Deploy per-region WAF v2 in `AppGatewaySubnet` | OWASP 3.2 Prevention mode | Front Door origin pool update |
| **Frontend Tier (2x VMs)** | `Frontend VM PublicIP` | 2x VMs in `FrontendSubnet` behind AppGW | Rehost / IaC rebuild; detach direct PublicIP | Frontend `NSG` + AppGW WAF | AppGW backend pool health green |
| **Internal Routing** | Direct Frontend-to-Backend | **Internal Load Balancer** | Standard ILB in `BackendSubnet` | Private IP health probe (`TCP 8080`) | DNS/app config pointer to ILB VIP |
| **Backend Tier (2x VMs)** | `Backend VM PublicIP` | 2x VMs in `BackendSubnet` behind ILB | Rehost via VPN Gateway; remove PublicIP | Backend `NSG` + Azure Firewall | ILB backend pool drain & switch |
| **Database Tier (1x VM)** | `Database VM PublicIP` | Database VM in `DatabaseSubnet` | Log shipping / backup restore via Storage Account | Database `NSG` + Key Vault secrets | Read-only freeze -> final restore -> cutover |
| **Admin Access** | Direct SSH/RDP on VM PublicIPs | **Azure Bastion** in `BastionSubnet` | Enable Bastion Standard; revoke VM PublicIPs | Bastion NSG + RBAC | Admin workflow switch to Bastion portal/CLI |
| **Hybrid Connectivity** | External transfer | **VPN Gateway (India VNet)** | Route-based BGP tunnel for migration sync | Azure Firewall inspection | Tunnel teardown/standby post-cutover |
