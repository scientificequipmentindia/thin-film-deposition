#!/usr/bin/env python3
"""
Spin Coating Film Thickness Estimator (Meyerhofer Empirical Model)
------------------------------------------------------------------
Estimates dry thin-film thickness across spin speeds (RPM) using a single
reference calibration point, following the empirical power-law relation:

    h = k * (c / c_ref) * (omega ** -alpha)

Where:
    h     = Predicted dry film thickness (nm)
    c     = Solution concentration (mg/mL or wt%)
    omega = Spin speed (RPM)
    alpha = Empirical exponent (typically ~0.50 for Newtonian fluids)

Maintained by Navson Technologies (https://navsontech.com)
License: MIT
"""

import argparse
import math
from typing import List, Tuple


def calibrate_constant(
    ref_thickness_nm: float,
    ref_rpm: float,
    ref_conc: float = 1.0,
    alpha: float = 0.5,
) -> float:
    """Calculates the system-specific empirical constant (k) from a known run."""
    if ref_thickness_nm <= 0 or ref_rpm <= 0 or ref_conc <= 0:
        raise ValueError("Reference thickness, RPM, and concentration must be > 0.")
    return ref_thickness_nm * (ref_rpm ** alpha) / ref_conc


def predict_thickness(
    k: float,
    target_rpm: float,
    target_conc: float = 1.0,
    alpha: float = 0.5,
) -> float:
    """Predicts dry film thickness (nm) for a given spin speed and concentration."""
    if target_rpm <= 0 or target_conc <= 0:
        raise ValueError("Target RPM and concentration must be > 0.")
    return k * target_conc * (target_rpm ** -alpha)


def predict_required_rpm(
    k: float,
    desired_thickness_nm: float,
    target_conc: float = 1.0,
    alpha: float = 0.5,
) -> float:
    """Calculates the spin speed (RPM) required to achieve a target thickness."""
    if desired_thickness_nm <= 0 or target_conc <= 0:
        raise ValueError("Desired thickness and concentration must be > 0.")
    return ((k * target_conc) / desired_thickness_nm) ** (1.0 / alpha)


def generate_spin_curve(
    k: float,
    rpm_list: List[int],
    conc: float = 1.0,
    alpha: float = 0.5,
) -> List[Tuple[int, float]]:
    """Generates a thickness lookup table across standard spin speeds."""
    return [(rpm, predict_thickness(k, rpm, conc, alpha)) for rpm in rpm_list]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Estimate spin-coated thin-film thickness using the Meyerhofer power-law model."
    )
    parser.add_argument(
        "--ref-thickness",
        type=float,
        default=420.0,
        help="Measured dry film thickness from calibration run in nm (default: 420.0 nm)",
    )
    parser.add_argument(
        "--ref-rpm",
        type=float,
        default=4000.0,
        help="Spin speed used during calibration run in RPM (default: 4000 RPM)",
    )
    parser.add_argument(
        "--ref-conc",
        type=float,
        default=1.0,
        help="Precursor concentration during calibration run in mg/mL or wt%% (default: 1.0)",
    )
    parser.add_argument(
        "--target-conc",
        type=float,
        default=None,
        help="New precursor concentration if scaling solution molarity/wt%% (default: same as ref-conc)",
    )
    parser.add_argument(
        "--alpha",
        type=float,
        default=0.5,
        help="Empirical spin exponent, typically 0.50 for Newtonian fluids (default: 0.5)",
    )
    parser.add_argument(
        "--desired-thickness",
        type=float,
        default=None,
        help="Optional: Target film thickness (nm) to solve for required RPM",
    )

    args = parser.parse_args()
    target_conc = args.target_conc if args.target_conc is not None else args.ref_conc

    k = calibrate_constant(
        ref_thickness_nm=args.ref_thickness,
        ref_rpm=args.ref_rpm,
        ref_conc=args.ref_conc,
        alpha=args.alpha,
    )

    print("\n=== Spin Coating Film Thickness Estimator ===")
    print(f"Calibration Baseline : {args.ref_thickness:.1f} nm @ {args.ref_rpm:.0f} RPM (Conc: {args.ref_conc})")
    print(f"Target Concentration : {target_conc} | Exponent (alpha): {args.alpha}")
    print(f"Empirical Constant k : {k:.2f}\n")

    if args.desired_thickness:
        req_rpm = predict_required_rpm(k, args.desired_thickness, target_conc, args.alpha)
        print(f"--> Required Spin Speed for {args.desired_thickness:.1f} nm: {req_rpm:.0f} RPM\n")

    standard_rpms = [1000, 1500, 2000, 2500, 3000, 4000, 5000, 6000, 8000, 10000]
    curve = generate_spin_curve(k, standard_rpms, target_conc, args.alpha)

    print(f"{'Spin Speed (RPM)':<20} | {'Estimated Thickness (nm)':<25}")
    print("-" * 48)
    for rpm, thickness in curve:
        marker = "  <-- Calibration" if math.isclose(rpm, args.ref_rpm) and math.isclose(target_conc, args.ref_conc) else ""
        print(f"{rpm:<20} | {thickness:<10.1f}{marker}")
    print()


if __name__ == "__main__":
    main()
