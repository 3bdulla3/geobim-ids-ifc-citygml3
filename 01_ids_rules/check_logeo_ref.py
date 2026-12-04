import sys
import ifcopenshell


def check_logeo_ref(ifc_path: str) -> dict[str, dict]:
    model = ifcopenshell.open(ifc_path)
    sites = model.by_type("IfcSite")

    level_results = {
        "LoGeoRef 10": {"passed": False, "missing": []},
        "LoGeoRef 20": {"passed": False, "missing": []},
        "LoGeoRef 30": {"passed": False, "missing": []},
        "LoGeoRef 40": {"passed": False, "missing": []},
        "LoGeoRef 50": {"passed": False, "missing": []},
    }

    if not sites:
        print("[FAIL] No IfcSite found.")
        for level in level_results:
            level_results[level]["missing"].append("IfcSite")
        return level_results

    missing_10: list[str] = []
    missing_20: list[str] = []
    missing_30: list[str] = []
    missing_40: list[str] = []
    missing_50: list[str] = []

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

        # --- LoGeoRef 30: Local / engineering placement presence ---
        placement = getattr(site, "ObjectPlacement", None)
        has_placement = placement is not None
        print(
            f"  [{'PASS' if has_placement else 'FAIL'}] [LoGeoRef 30] "
            f"ObjectPlacement present: {has_placement}"
        )
        if not has_placement:
            missing_30.append("ObjectPlacement")
        else:
            rel_placement = getattr(placement, "RelativePlacement", None)
            has_rel = rel_placement is not None
            print(
                f"  [{'PASS' if has_rel else 'FAIL'}] [LoGeoRef 30] "
                f"RelativePlacement present: {has_rel}"
            )
            if not has_rel:
                missing_30.append("RelativePlacement")
            else:
                location = getattr(rel_placement, "Location", None)
                coords = getattr(location, "Coordinates", None) if location else None
                has_coords = bool(coords and len(coords) >= 2)
                print(
                    f"  [{'PASS' if has_coords else 'FAIL'}] [LoGeoRef 30] "
                    f"Location.Coordinates present: {has_coords} ({coords!r})"
                )
                if not has_coords:
                    missing_30.append("Location.Coordinates")

    # --- LoGeoRef 40 & 50: Top-level GeometricRepresentationContext ---
    print("Checking IfcGeometricRepresentationContext for TrueNorth & MapConversion...")
    contexts = [
        c
        for c in model.by_type("IfcGeometricRepresentationContext")
        if not c.is_a("IfcGeometricRepresentationSubContext")
        and getattr(c, "ContextType", None) == "Model"
    ] or [
        c
        for c in model.by_type("IfcGeometricRepresentationContext")
        if not c.is_a("IfcGeometricRepresentationSubContext")
    ]

    if not contexts:
        print("  [FAIL] [LoGeoRef 40] No top-level IfcGeometricRepresentationContext found.")
        missing_40.append("IfcGeometricRepresentationContext")
        print("  [FAIL] [LoGeoRef 50] No top-level IfcGeometricRepresentationContext found.")
        missing_50.append("IfcGeometricRepresentationContext")
    else:
        for ctx in contexts:
            # --- LoGeoRef 40: TrueNorth ---
            true_north = getattr(ctx, "TrueNorth", None)
            has_tn = true_north is not None
            print(
                f"  [{'PASS' if has_tn else 'FAIL'}] [LoGeoRef 40] "
                f"Context #{ctx.id()} TrueNorth present: {has_tn}"
            )
            if not has_tn:
                missing_40.append("TrueNorth")
            else:
                ratios = getattr(true_north, "DirectionRatios", None)
                has_ratios = bool(ratios and len(ratios) >= 2)
                print(
                    f"  [{'PASS' if has_ratios else 'FAIL'}] [LoGeoRef 40] "
                    f"TrueNorth.DirectionRatios present: {has_ratios} ({ratios!r})"
                )
                if not has_ratios:
                    missing_40.append("TrueNorth.DirectionRatios")

            # --- LoGeoRef 50: IfcMapConversion & IfcProjectedCRS ---
            coord_ops = getattr(ctx, "HasCoordinateOperation", None) or ()
            map_convs = [op for op in coord_ops if op.is_a("IfcMapConversion")]
            if not map_convs:
                print(
                    f"  [FAIL] [LoGeoRef 50] Context #{ctx.id()} "
                    "HasCoordinateOperation (IfcMapConversion) is missing."
                )
                missing_50.append("IfcMapConversion")
            else:
                for mc in map_convs:
                    print(f"  [PASS] [LoGeoRef 50] IfcMapConversion exists (#{mc.id()})")
                    for attr in ("Eastings", "Northings", "OrthogonalHeight"):
                        val = getattr(mc, attr, None)
                        present = val is not None
                        print(
                            f"  [{'PASS' if present else 'FAIL'}] [LoGeoRef 50] "
                            f"{attr} present: {present} ({val!r})"
                        )
                        if not present:
                            missing_50.append(attr)

                    target_crs = getattr(mc, "TargetCRS", None)
                    if target_crs is None:
                        print("  [FAIL] [LoGeoRef 50] TargetCRS (IfcProjectedCRS) is missing.")
                        missing_50.append("TargetCRS")
                    else:
                        crs_name = getattr(target_crs, "Name", None)
                        has_crs_name = bool(crs_name and str(crs_name).strip())
                        print(
                            f"  [{'PASS' if has_crs_name else 'FAIL'}] [LoGeoRef 50] "
                            f"TargetCRS.Name present: {has_crs_name} ({crs_name!r})"
                        )
                        if not has_crs_name:
                            missing_50.append("TargetCRS.Name")

    # Deduplicate while preserving order
    unique_missing_10 = list(dict.fromkeys(missing_10))
    unique_missing_20 = list(dict.fromkeys(missing_20))
    unique_missing_30 = list(dict.fromkeys(missing_30))
    unique_missing_40 = list(dict.fromkeys(missing_40))
    unique_missing_50 = list(dict.fromkeys(missing_50))

    level_results["LoGeoRef 10"] = {
        "passed": len(unique_missing_10) == 0,
        "missing": unique_missing_10,
    }
    level_results["LoGeoRef 20"] = {
        "passed": len(unique_missing_20) == 0,
        "missing": unique_missing_20,
    }
    level_results["LoGeoRef 30"] = {
        "passed": len(unique_missing_30) == 0,
        "missing": unique_missing_30,
    }
    level_results["LoGeoRef 40"] = {
        "passed": len(unique_missing_40) == 0,
        "missing": unique_missing_40,
    }
    level_results["LoGeoRef 50"] = {
        "passed": len(unique_missing_50) == 0,
        "missing": unique_missing_50,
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