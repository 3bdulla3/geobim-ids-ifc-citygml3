import sys
import ifcopenshell


def check_logeo_ref(ifc_path: str) -> bool:
    model = ifcopenshell.open(ifc_path)
    sites = model.by_type("IfcSite")

    if not sites:
        print("[FAIL] No IfcSite found.")
        return False

    passed = True

    for site in sites:
        print(f"Checking IfcSite ({site.GlobalId})...")

        # --- LoGeoRef 10: Postal Address presence ---
        addr = site.SiteAddress
        if addr is None:
            print("  [FAIL] [LoGeoRef 10] SiteAddress is missing.")
            passed = False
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
                passed = False

            for attr in ("Town", "Region", "Country"):
                val = getattr(addr, attr, None)
                present = bool(val and str(val).strip())
                print(
                    f"  [{'PASS' if present else 'FAIL'}] [LoGeoRef 10] "
                    f"{attr} present: {present} ({val!r})"
                )
                if not present:
                    passed = False

        # --- LoGeoRef 20: Geographic reference attributes presence ---
        for attr in ("RefLatitude", "RefLongitude", "RefElevation"):
            val = getattr(site, attr, None)
            present = val is not None
            print(
                f"  [{'PASS' if present else 'FAIL'}] [LoGeoRef 20] "
                f"{attr} present: {present} ({val!r})"
            )
            if not present:
                passed = False

    return passed


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python 01_ids_rules/check_logeo_ref.py <path/to/model.ifc>")
        sys.exit(1)

    ok = check_logeo_ref(sys.argv[1])
    print("RESULT:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)