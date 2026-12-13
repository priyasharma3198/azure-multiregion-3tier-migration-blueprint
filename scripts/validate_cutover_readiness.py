"""Validate dual-region cutover readiness against the HLD topology specification."""
from __future__ import annotations

import argparse
import ipaddress
import json
import pathlib
import sys

REQUIRED_SUBNETS = {"FrontendSubnet", "BackendSubnet", "DatabaseSubnet", "AzureBastionSubnet"}


def validate_config(config_path: pathlib.Path) -> list[str]:
    data = json.loads(config_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    regions = data.get("regions", {})

    if "india" not in regions or "usa" not in regions:
        errors.append("Both 'india' and 'usa' regions are required per the HLD.")
        return errors

    india_net = ipaddress.ip_network(regions["india"]["vnet_cidr"])
    usa_net = ipaddress.ip_network(regions["usa"]["vnet_cidr"])
    if india_net.overlaps(usa_net):
        errors.append(f"VNet CIDR overlap detected: {india_net} overlaps {usa_net}")

    for region_name, cfg in regions.items():
        subnets = set(cfg.get("required_subnets", []))
        missing_subnets = REQUIRED_SUBNETS - subnets
        if missing_subnets:
            errors.append(f"{region_name}: missing HLD subnets {sorted(missing_subnets)}")
        if cfg.get("waf_mode") != "Prevention":
            errors.append(f"{region_name}: Application Gateway WAF must be in Prevention mode.")
        if not cfg.get("key_vault_expected", False):
            errors.append(f"{region_name}: Azure Key Vault must be provisioned.")
        if cfg.get("allow_vm_public_ips", True):
            errors.append(f"{region_name}: VM direct PublicIPs must be disabled; use Azure Bastion.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate HLD migration cutover targets.")
    parser.add_argument("--config", required=True, help="Path to cutover-targets.json")
    args = parser.parse_args()

    errors = validate_config(pathlib.Path(args.config))
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    print("[PASS] Dual-region HLD cutover configuration validated (India + USA).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
