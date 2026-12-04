import sys
import ifcopenshell


def check_logeo_ref(ifc_path: str) -> dict[str, dict]:
    model = ifcopenshell.open(ifc_path)
    sites = model.by_type("IfcSite")

    level_results = {
        "LoGeoRef 10": {"passed": False, "missing": []},
        "LoGeoRef 20": {"passed": False, "missing": []},
    }

    if not sites:
        print("[FAIL] No IfcSite found.")
        level_results["LoGeoRef 10"]["missing"].append("IfcSite")
        level_results["LoGeoRef 20"]["missing"].append("IfcSite")
        return level_results

    missing_10: list[str] = []
    missing_20: list[str] = []

    for site in sites:
        print(f"Checking IfcSite ({site.GlobalId})...")

        # --- LoGeoRef 10: Postal Address presence ---
        addr = site.SiteAddress
        if addr is None:
            print("  [FAIL] [LoGeoRef 10] SiteAddress is missing.")
            missing_10.append("SiteAddress")
        else:
            print(f"  [PASS] [LoGeoRef 10] SiteAddress exists (#{addr.id()})")

            has_lines = bool(
                addr.AddressLines and any(str(line).strip() for line in addr.AddressLines)
            )
            print(
                f"  [{'PASS' if has_lines else 'FAIL'}] [LoGeoRef 10] "
                f"AddressLines present: {has_lines}"
            )
            if not has_lines:
                missing_10.append("AddressLines")

            for attr in ("Town", "Region", "Country"):
                val = getattr(addr, attr, None)
                present = bool(val and str(val).strip())
                print(
                    f"  [{'PASS' if present else 'FAIL'}] [LoGeoRef 10] "
                    f"{attr} present: {present} ({val!r})"
                )
                if not present:
                    missing_10.append(attr)

        # --- LoGeoRef 20: Geographic reference attributes presence ---
        for attr in ("RefLatitude", "RefLongitude", "RefElevation"):
            val = getattr(site, attr, None)
            present = val is not None
            print(
                f"  [{'PASS' if present else 'FAIL'}] [LoGeoRef 20] "
                f"{attr} present: {present} ({val!r})"
            )
            if not present:
                missing_20.append(attr)

    # Deduplicate while preserving order in case a model has multiple IfcSite entities
    unique_missing_10 = list(dict.fromkeys(missing_10))
    unique_missing_20 = list(dict.fromkeys(missing_20))

    level_results["LoGeoRef 10"] = {
        "passed": len(unique_missing_10) == 0,
        "missing": unique_missing_10,
    }
    level_results["LoGeoRef 20"] = {
        "passed": len(unique_missing_20) == 0,
        "missing": unique_missing_20,
    }

    print("\n--- Summary by LoGeoRef Level ---")
    for level, info in level_results.items():
        if info["passed"]:
            print(f"  {level}: PASS")
        else:
            missing_str = ", ".join(info["missing"])
            print(f"  {level}: FAIL (missing: {missing_str})")

    return level_results


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python 01_ids_rules/check_logeo_ref.py <path/to/model.ifc>")
        sys.exit(1)

    results = check_logeo_ref(sys.argv[1])
    any_passed = any(info["passed"] for info in results.values())
    sys.exit(0 if any_passed else 1)