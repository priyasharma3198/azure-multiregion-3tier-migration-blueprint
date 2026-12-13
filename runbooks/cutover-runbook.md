# Dual-Region Cutover & Rollback Runbook

## 1. Cutover Window Overview
- **Target Architecture:** `Users -> Azure Front Door -> Regional AppGW (WAF v2) -> Frontend VMs -> Internal LB -> Backend VMs -> Database VM`
- **Admin Plane:** `Administrator -> Azure Bastion -> Backend VMs / Database VM`

## 2. Step-by-Step Cutover Execution
1. **T-60 min (Pre-Flight):** Run `python scripts/validate_cutover_readiness.py --config config/cutover-targets.json`.
2. **T-30 min (Data Freeze & Sync):** Quiesce writes on source DB, ship final transaction log via **VPN Gateway** / **Storage Account**, restore to **Database VM** in `DatabaseSubnet`.
3. **T-15 min (Tier Verification):**
   - Connect via **Azure Bastion** to Backend VMs and verify DB connectivity over `DatabaseSubnet`.
   - Confirm **Internal Load Balancer** probe (`TCP 8080`) passes on both Backend VMs.
   - Confirm **Application Gateway (WAF)** health probe passes on both Frontend VMs.
4. **T-00 min (Traffic Shift):** Shift **Azure Front Door** origin group traffic to `India` and `USA` Application Gateway origins.
5. **T+15 min (Smoke Test & Harden):** Run `powershell -File scripts/Test-EndpointHealth.ps1` and confirm direct VM PublicIPs are detached.

## 3. Rollback Triggers & Procedure
- **Triggers:** HTTP 5xx rate > 2% for 5 minutes in **Azure Monitor**, Internal LB probe failure, or DB replication mismatch.
- **Rollback Steps:**
  1. Revert **Azure Front Door** origin weight back to standby/legacy origin (RTO < 2 minutes).
  2. Re-open source DB writes and preserve Azure **Storage Account** snapshot for post-mortem.
