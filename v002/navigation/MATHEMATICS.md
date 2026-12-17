# Conventional navigation mathematics

## Coordinate conventions
- Latitude and longitude: geodetic degrees, WGS 84 ellipsoid; height is ellipsoidal meters, not elevation above mean sea level.
- ECEF: right-handed Earth-centered, Earth-fixed Cartesian coordinates, SI meters. Positive X intersects equator/Greenwich; Y is 90 degrees east; Z is north.
- ENU: local east, north, up relative to a stored geodetic reference. ENU is a local tangent frame; a chord is not a road distance or ellipsoidal geodesic.
- Velocity: ECEF meters/s, supplied record only. Quaternion: Hamilton (w,x,y,z), normalized metadata; no attitude estimator or transform implemented.

With semimajor axis a=6378137 m, flattening f=1/298.257223563, e²=f(2−f), geodetic latitude φ and longitude λ:

    N = a/sqrt(1−e² sin²φ)
    x = (N+h)cosφ cosλ
    y = (N+h)cosφ sinλ
    z = (N(1−e²)+h)sinφ

The inverse uses fixed-point latitude iteration and a near-pole height projection with explicit pole handling. Earth center and far-interior points are outside the domain. At an exact pole longitude is undefined, conventionally returned as zero. Supported input heights: −10 km to 100,000 km; not a deep Earth model. Coordinate precision does not imply sensor accuracy.

For d = r_target − r_origin, the orthonormal ENU basis (rows) is:

    [−sinλ,                cosλ,               0    ]
    [−sinφ cosλ,          −sinφ sinλ,          cosφ ]
    [ cosφ cosλ,           cosφ sinλ,          sinφ ]

ENU = R d, ECEF = r_origin + Rᵀ ENU. See ESA Navipedia [N02, N03].

## Earth rotation and time
The demonstration uses Rz(ωt) to rotate an Earth-fixed vector into toy inertial axes initially aligned at t=0, with constant nominal rotation ω=7.292115e−5 rad/s. This is not an operational ITRF/GCRS transform. An actual celestial/terrestrial frame transformation needs IERS Earth orientation (UT1, polar motion, precession/nutation, time conventions) and relevant ephemerides [N04, N05]. No solar/orbital propagation is implemented. GNSS supplies present positioning/time under conventional physics; it cannot retrieve occupancy or a measurement from an arbitrary past event.

Three time fields remain separate:
1. Observed UTC label: normalized offset-aware ISO 8601 string, not GNSS time or TAI; Python datetime does not represent leap seconds.
2. Logical simulation seconds: may move back to the checkpoint in the model.
3. Cumulative simulation elapsed seconds: increases with modeled forward progression and never rewinds.

None of these is independently measured traveler proper time. An actual relativistic clock comparison requires calibrated clocks and known trajectories; differential aging does not demonstrate earlier arrival. Time differences between stored UTC labels are ordinary application-level datetime differences, not exact continuous SI intervals across leap seconds.

## Uncertainty
The destination comparator computes relative ENU displacement, ECEF chord length, timestamp-label difference, logical timestamp difference and hypot(σ₁,σ₂), assuming independent scalar position uncertainties. Real GNSS/IMU errors are anisotropic and correlated; require covariance propagation, reference-frame and timing uncertainty, and measurement calibration. No clearance decision or safety certification follows from this result. Identical acceleration vectors can occur at multiple positions; an accelerometer measures specific force (including support/acceleration effects), not an absolute gravimetric location ID. VGL-inspired comparison is only a vector-distance calculation.
