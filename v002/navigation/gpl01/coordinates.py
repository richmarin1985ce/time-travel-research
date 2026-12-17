"""WGS 84 ellipsoidal and local-frame mathematics (SI units)."""
from dataclasses import dataclass
from math import (atan2, cos, degrees, hypot, isfinite, pi, radians, sin,
                  sqrt)
from typing import Iterable

A = 6378137.0
F = 1 / 298.257223563
B = A * (1 - F)
E2 = F * (2 - F)
OMEGA_NOMINAL = 7.292115e-5  # rad/s; illustrative constant rotation only
Vector = tuple[float, float, float]

def vector(values: Iterable[float]) -> Vector:
    out = tuple(float(x) for x in values)
    if len(out) != 3 or not all(isfinite(x) for x in out):
        raise ValueError("expected three finite coordinates")
    return out

@dataclass(frozen=True)
class Geodetic:
    lat_deg: float
    lon_deg: float
    h_m: float

    def __post_init__(self):
        if not all(isfinite(x) for x in (self.lat_deg,self.lon_deg,self.h_m)):
            raise ValueError("non-finite geodetic coordinate")
        if not -90 <= self.lat_deg <= 90 or not -180 <= self.lon_deg <= 180:
            raise ValueError("latitude/longitude outside range")
        if self.h_m < -10000 or self.h_m > 1e8:
            raise ValueError("height outside supported surface-to-orbit range")

def geodetic_to_ecef(p: Geodetic) -> Vector:
    lat, lon = radians(p.lat_deg), radians(p.lon_deg)
    s, c = sin(lat), cos(lat)
    n = A / sqrt(1 - E2*s*s)
    return ((n+p.h_m)*c*cos(lon), (n+p.h_m)*c*sin(lon),
            (n*(1-E2)+p.h_m)*s)

def ecef_to_geodetic(xyz: Vector) -> Geodetic:
    x,y,z = vector(xyz)
    p = hypot(x,y)
    if hypot(p,z) < B-10000-1e-6:
        raise ValueError("outside supported near-surface / exterior domain")
    if p < 1e-8:
        return Geodetic(90.0 if z>0 else -90.0,0.0,_bound_height(abs(z)-B))
    lon = atan2(y,x)
    lat = atan2(z,p*(1-E2))
    for _ in range(30):
        n = A/sqrt(1-E2*sin(lat)**2)
        new = atan2(z+E2*n*sin(lat),p)
        if abs(new-lat) < 1e-14:
            lat=new
            break
        lat=new
    else:
        raise ArithmeticError("geodetic inverse did not converge")
    # Projection form avoids division by cos(latitude) near the poles.
    h = p*cos(lat)+z*sin(lat)-A*sqrt(1-E2*sin(lat)**2)
    return Geodetic(degrees(lat),degrees(lon),_bound_height(h))

def _bound_height(h):
    if -10000-1e-6 <= h < -10000: return -10000.0
    if 1e8 < h <= 1e8+1e-6: return 1e8
    return h

def enu_basis(origin: Geodetic) -> tuple[Vector, Vector, Vector]:
    lat,lon=radians(origin.lat_deg),radians(origin.lon_deg)
    return ((-sin(lon),cos(lon),0.0),
            (-sin(lat)*cos(lon),-sin(lat)*sin(lon),cos(lat)),
            (cos(lat)*cos(lon),cos(lat)*sin(lon),sin(lat)))

def ecef_to_enu(xyz: Vector, origin: Geodetic) -> Vector:
    xyz=vector(xyz)
    base=geodetic_to_ecef(origin)
    d=tuple(x-y for x,y in zip(xyz,base))
    return tuple(sum(i*j for i,j in zip(row,d)) for row in enu_basis(origin))

def enu_to_ecef(enu: Vector, origin: Geodetic) -> Vector:
    enu=vector(enu)
    base=geodetic_to_ecef(origin)
    rows=enu_basis(origin)
    return tuple(base[j]+sum(enu[i]*rows[i][j] for i in range(3)) for j in range(3))

def rotate_z(xyz: Vector, angle_rad: float) -> Vector:
    x,y,z=vector(xyz)
    if not isfinite(angle_rad): raise ValueError("non-finite angle")
    c,s=cos(angle_rad),sin(angle_rad)
    return (c*x-s*y,s*x+c*y,z)

def ecef_to_demo_inertial(xyz: Vector, elapsed_s: float) -> Vector:
    """Synthetic inertial axes aligned at t=0; NOT ITRF->GCRS."""
    if not isfinite(elapsed_s): raise ValueError("non-finite time")
    return rotate_z(xyz,OMEGA_NOMINAL*elapsed_s)

def demo_inertial_to_ecef(xyz: Vector, elapsed_s: float) -> Vector:
    return ecef_to_demo_inertial(xyz,-elapsed_s)

def quaternion_normalized(q):
    """Hamilton convention (w,x,y,z), normalized; orientation metadata only."""
    q=tuple(float(v) for v in q)
    if len(q)!=4 or not all(isfinite(v) for v in q): raise ValueError("invalid quaternion")
    n=hypot(*q)
    if n<1e-12: raise ValueError("degenerate quaternion")
    return tuple(v/n for v in q)
