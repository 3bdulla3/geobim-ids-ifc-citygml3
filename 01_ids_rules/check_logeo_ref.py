import sys
import ifcopenshell


def check_logeo_ref(ifc_path: str) -> dict[str, bool]:
    model = ifcopenshell.open(ifc_path)
    sites = model.by_type("IfcSite")

    level_status = {
        "LoGeoRef 10": False,
        "LoGeoRef 20": False,
    }

    if not sites:
        print("[FAIL] No IfcSite found.")
        return level_status

    level_10_passed = True
    level_20_passed = True

    for site in sites:
        print(f"Checking IfcSite ({site.GlobalId})...")

        # --- LoGeoRef 10: Postal Address presence ---
        addr = site.SiteAddress
        if addr is None:
            print("  [FAIL] [LoGeoRef 10] SiteAddress is missing.")
            level_10_passed = False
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
                level_10_passed = False

            for attr in ("Town", "Region", "Country"):
                val = getattr(addr, attr, None)
                present = bool(val and str(val).strip())
                print(
                    f"  [{'PASS' if present else 'FAIL'}] [LoGeoRef 10] "
                    f"{attr} present: {present} ({val!r})"
                )
                if not present:
                    level_10_passed = False

        # --- LoGeoRef 20: Geographic reference attributes presence ---
        for attr in ("RefLatitude", "RefLongitude", "RefElevation"):
            val = getattr(site, attr, None)
            present = val is not None
            print(
                f"  [{'PASS' if present else 'FAIL'}] [LoGeoRef 20] "
                f"{attr} present: {present} ({val!r})"
            )
            if not present:
                level_20_passed = False

    level_status["LoGeoRef 10"] = level_10_passed
    level_status["LoGeoRef 20"] = level_20_passed

    print("\n--- Summary by LoGeoRef Level ---")
    for level, ok in level_status.items():
        print(f"  {level}: {'PASS' if ok else 'FAIL'}")

    return level_status


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python 01_ids_rules/check_logeo_ref.py <path/to/model.ifc>")
        sys.exit(1)

    results = check_logeo_ref(sys.argv[1])
    any_passed = any(results.values())
    sys.exit(0 if any_passed else 1)