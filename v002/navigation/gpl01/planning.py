"""Conventional relative-position calculations on stored records."""
from datetime import datetime
from math import hypot
from .coordinates import geodetic_to_ecef, ecef_to_enu

def plan_destination(current, target):
    """A coordinate comparison, not a trajectory or executable travel plan."""
    if current.frame!=target.frame:
        raise ValueError("reference frames must match")
    enu=ecef_to_enu(geodetic_to_ecef(target.position),current.position)
    t0=datetime.fromisoformat(current.observed_utc.replace("Z","+00:00"))
    t1=datetime.fromisoformat(target.observed_utc.replace("Z","+00:00"))
    return {"current":current.id,"target":target.id,"frame":target.frame,
            "relative_enu_m":enu,"ecef_chord_distance_m":hypot(*enu),
            "utc_label_difference_s":(t1-t0).total_seconds(),
            "logical_difference_s":target.logical_s-current.logical_s,
            "position_sigma_independent_m":hypot(current.position_sigma_m,target.position_sigma_m),
            "uncertainty_assumption":"independent scalar position uncertainties; not a clearance bound",
            "physical_destination":"unknown","physical_activation":False}
