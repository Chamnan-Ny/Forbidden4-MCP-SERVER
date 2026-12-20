# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-434CF69B327A89E1`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: findmyring/solve/solver.py
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/findmyring/solve/solver.py
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Information-optimal Monte-Carlo binary search on the sphere.

## Concept

Information-optimal Monte-Carlo binary search on the sphere.

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous
- Angular

## Tools

numpy

## Phases

### analysis: Review the documented script

Information-optimal Monte-Carlo binary search on the sphere.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
"""Information-optimal Monte-Carlo binary search on the sphere."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Iterable

import numpy as np

from sphere import (
    cluster_diameter_m,
    haversine_m,
    sample_uniform_sphere,
    spherical_centroid,
)

@dataclass
class Probe:
    lat: float
    lon: float
    radius_m: float
    found: bool

# Oracle takes (lat, lon, radius_m) and returns (found: bool, attempts_left: int|None).
Oracle = Callable[[float, float, float], tuple[bool, int | None]]

def _apply_constraint(lat: np.ndarray, lon: np.ndarray, p: Probe) -> np.ndarray:
    d = haversine_m(p.lat, p.lon, lat, lon)
    return d  p.radius_m

def _resample(
    constraints: Iterable[Probe],
    target: int,
    rng: np.random.Generator,
    bbox_center_lat: float,
    bbox_center_lon: float,
    bbox_radius_m: float,
    *,
    max_batches: int = 60,
) -> tuple[np.ndarray, np.ndarray]:
    """Generate ~target points satisfying every probe constraint.

    Strategy: rejection sampling around current centroid with progressively
    tighter proposal cap. The cap is parameterised by `bbox_radius_m`; we
    sample uniformly inside that cap and keep points satisfying all probes.
    """
    constraints = list(constraints)
    kept_lat: list[np.ndarray] = []
    kept_lon: list[np.ndarray] = []
    kept = 0

    # Sample uniformly inside a cap of given angular radius around (clat, clon).
    # Use the formula: pick cos(theta) uniform in [cos(alpha), 1], phi uniform [0, 2π].
    # Then rotate from north pole to (clat, clon).
    alpha = bbox_radius_m / 6_371_000.0  # angular radius (radians)
    cos_alpha = float(np.cos(alpha))

    # Rotation: from north pole frame → (clat, clon)
    clat = np.deg2rad(bbox_center_lat)
    clon = np.deg2rad(bbox_center_lon)
    # Build rotation matrix that maps (0,0,1) → centre vector.
    cv = np.array(
        [np.cos(clat) * np.cos(clon), np.cos(clat) * np.sin(clon), np.sin(clat)]
    )
    # Pick any axis perpendicular to z-axis and cv to rotate around.
    # Use Rodrigues with axis = z × cv normalised.
    z = np.array([0.0, 0.0, 1.0])
    axis = np.cross(z, cv)
    axis_norm = np.linalg.norm(axis)
    if axis_norm  0 else np.diag([1.0, -1.0, -1.0])
    else:
        axis /= axis_norm
        cos_t = cv[2]  # dot(z, cv)
        sin_t = axis_norm
        K = np.array(
            [
                [0, -axis[2], axis[1]],
                [axis[2], 0, -axis[0]],
                [-axis[1], axis[0], 0],
            ]
        )
        R = np.eye(3) + sin_t * K + (1.0 - cos_t) * (K @ K)

    batch_size = max(target * 4, 4096)
    for _ in range(max_batches):
        if kept >= target:
            break
        # Cap-uniform sampling
        u = rng.random(batch_size)
        cos_theta = cos_alpha + (1.0 - cos_alpha) * u
        sin_theta = np.sqrt(np.clip(1.0 - cos_theta * cos_theta, 0.0, 1.0))
        phi = rng.random(batch_size) * (2.0 * np.pi)
        local = np.stack(
            [sin_theta * np.cos(phi), sin_theta * np.sin(phi), cos_theta], axis=-1
        )
        world = local @ R.T  # rotate
        lat = np.rad2deg(np.arcsin(np.clip(world[:, 2], -1.0, 1.0)))
        lon = np.rad2deg(np.arctan2(world[:, 1], world[:, 0]))
        mask = np.ones(batch_size, dtype=bool)
        for p in constraints:
            mask &= _apply_constraint(lat, lon, p)
        if mask.any():
            kept_lat.append(lat[mask])
            kept_lon.append(lon[mask])
            kept += int(mask.sum())

    if kept == 0:
        # Fallback: keep current centre alone — caller should treat as collapse.
        return np.array([bbox_center_lat]), np.array([bbox_center_lon])
    return np.concatenate(kept_lat)[:target], np.concatenate(kept_lon)[:target]

def _pick_probe_centre(
    lat: np.ndarray,
    lon: np.ndarray,
    rng: np.random.Generator,
    *,
    trials: int = 12,
) -> tuple[float, float, float]:
    """Pick (lat, lon, r) that minimises max post-split cluster diameter.

    Tries several random candidate-points as probe centres, computes median
    distance r, splits, and scores by max(diameter_inside, diameter_outside).
    Picks the lowest score. For uniform clouds the choice is roughly equivalent
    to a random candidate, but for elongated/annular clouds it favours probes
    that cut perpendicular to the long axis.
    """
    n = len(lat)
    if n == 1:
        return float(lat[0]), float(lon[0]), 1.0

    # Limit candidate count for speed when n huge.
    sample_idx = rng.integers(0, n, min(trials, n))
    best_score = float("inf")
    best = None
    for idx in sample_idx:
        c_lat = float(lat[idx])
        c_lon = float(lon[idx])
        d = haversine_m(c_lat, c_lon, lat, lon)
        r = float(np.median(d))
        if r  tuple[float, float, list[Probe]]:
    """Run binary-search localisation. Returns (final_lat, final_lon, probes_log)."""
    rng = np.random.default_rng(seed)
    lat, lon = sample_uniform_sphere(initial_n, rng)
    constraints: list[Probe] = []
    attempts_left = initial_attempts

    while attempts_left > 1:
        # Diagnostics from centroid (only for logging / stop check).
        cc_lat, cc_lon = spherical_centroid(lat, lon)
        cc_d = haversine_m(cc_lat, cc_lon, lat, lon)
        diameter = float(2.0 * cc_d.max())

        if diameter  tuple[np.ndarray, np.ndarray]:
    """Densify by sampling existing points with replacement + small Gaussian
    jitter, then re-applying constraints. Preserves spatial distribution.

    Jitter sigma = max(cluster radius / 4, 1m).
    """
    if len(lat) == 0:
        return lat, lon
    cc_lat, cc_lon = spherical_centroid(lat, lon)
    radii = haversine_m(cc_lat, cc_lon, lat, lon)
    sigma_m = max(float(radii.max()) / 4.0, 1.0)
    # Convert metres to degrees: 1 deg lat ≈ 111_320 m; lon scaled by cos(lat).
    deg_per_m_lat = 1.0 / 111_320.0
    rounds = 0
    out_lat: list[np.ndarray] = []
    out_lon: list[np.ndarray] = []
    have = 0
    while have < target and rounds < 30:
        rounds += 1
        batch = max(target * 2, 4096)
        idx = rng.integers(0, len(lat), batch)
        nlat = lat[idx]
        nlon = lon[idx]
        jl = rng.normal(0.0, sigma_m * deg_per_m_lat, batch)
        cos_lat = np.cos(np.deg2rad(nlat))
        # avoid division by zero near poles
        cos_lat = np.where(np.abs(cos_lat) < 1e-3, 1e-3, cos_lat)
        jo = rng.normal(0.0, sigma_m * deg_per_m_lat, batch) / cos_lat
        nlat = nlat + jl
        nlon = nlon + jo
        # clamp lat into [-90, 90]; wrap lon into [-180, 180]
        nlat = np.clip(nlat, -89.999, 89.999)
        nlon = ((nlon + 180.0) % 360.0) - 180.0
        mask = np.ones(batch, dtype=bool)
        for p in constraints:
            mask &= _apply_constraint(nlat, nlon, p)
        if mask.any():
            out_lat.append(nlat[mask])
            out_lon.append(nlon[mask])
            have += int(mask.sum())
    if have == 0:
        return lat, lon
    return np.concatenate(out_lat)[:target], np.concatenate(out_lon)[:target]
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `findmyring/solve/solver.py`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/findmyring/solve/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
