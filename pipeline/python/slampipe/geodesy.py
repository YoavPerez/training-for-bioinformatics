"""Module 1: WGS84 -> ECEF -> local ENU conversions.

All angles are in degrees at the API boundary, heights in metres above the ellipsoid.
"""

import numpy as np

# WGS84 ellipsoid constants.
WGS84_A = 6378137.0
WGS84_F = 1.0 / 298.257223563
WGS84_E2 = WGS84_F * (2.0 - WGS84_F)


def wgs84_to_ecef(lat_deg, lon_deg, h):
    """Geodetic coordinates -> ECEF [m]. Accepts scalars or arrays; returns shape (..., 3)."""
    lat = np.radians(np.asarray(lat_deg, dtype=float))
    lon = np.radians(np.asarray(lon_deg, dtype=float))
    h = np.asarray(h, dtype=float)
    n = WGS84_A / np.sqrt(1.0 - WGS84_E2 * np.sin(lat) ** 2)
    x = (n + h) * np.cos(lat) * np.cos(lon)
    y = (n + h) * np.cos(lat) * np.sin(lon)
    z = (n * (1.0 - WGS84_E2) + h) * np.sin(lat)
    return np.stack([x, y, z], axis=-1)


def ecef_to_enu(p_ecef, ref_lat_deg, ref_lon_deg, ref_h):
    """ECEF points (..., 3) -> local ENU (..., 3) with origin at the reference geodetic point."""
    lat = np.radians(ref_lat_deg)
    lon = np.radians(ref_lon_deg)
    origin = wgs84_to_ecef(ref_lat_deg, ref_lon_deg, ref_h)
    r_enu_ecef = np.array(
        [
            [-np.sin(lon), np.cos(lon), 0.0],
            [-np.sin(lat) * np.cos(lon), -np.sin(lat) * np.sin(lon), np.cos(lat)],
            [np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)],
        ]
    )
    return (np.asarray(p_ecef, dtype=float) - origin) @ r_enu_ecef.T


def wgs84_to_enu(lat_deg, lon_deg, h, ref_lat_deg, ref_lon_deg, ref_h):
    """Geodetic -> local ENU. Provided: composes the two functions above."""
    return ecef_to_enu(wgs84_to_ecef(lat_deg, lon_deg, h), ref_lat_deg, ref_lon_deg, ref_h)
