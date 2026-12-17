"""Discrete synthetic buffer/coexistence model, deliberately no physical output."""
from dataclasses import dataclass
from math import isfinite, dist
from .coordinates import vector

@dataclass(frozen=True)
class Occupancy:
    actor: str
    center_enu_m: tuple
    radius_m: float
    start_s: float
    end_s: float

    def __post_init__(self):
        object.__setattr__(self,"center_enu_m",vector(self.center_enu_m))
        if not self.actor or not all(isfinite(v) for v in (self.radius_m,self.start_s,self.end_s)):
            raise ValueError("invalid occupancy")
        if self.radius_m<=0 or self.start_s<0 or self.end_s<=self.start_s:
            raise ValueError("invalid radius/interval")

def conflicts(a,b,margin_m=0.0):
    if not isfinite(margin_m) or margin_m<0: raise ValueError("invalid margin")
    overlap=max(a.start_s,b.start_s)<min(a.end_s,b.end_s)
    return overlap and dist(a.center_enu_m,b.center_enu_m)<=a.radius_m+b.radius_m+margin_m

class Simulation:
    def __init__(self,store,checkpoint_id,participants=("A","B")):
        self.store=store
        self.anchor=store.get(checkpoint_id)
        if self.anchor.source!="synthetic": raise ValueError("simulation requires synthetic checkpoint")
        self.participants=frozenset(participants)
        if len(self.participants)!=2 or not all(isinstance(x,str) and x.strip() for x in self.participants):
            raise ValueError("two distinct synthetic participant IDs required")
        self.logical_s=self.anchor.logical_s
        self.elapsed_s=0.0
        self.approvals=set()
        self.cancelled=False
        self.memory=[] # modeled labels, not biological state
        self.recovery=0.0 # arbitrary unitless state variable
        self.passes=0
    def advance(self,seconds,experience=""):
        if self.cancelled: raise RuntimeError("cancelled")
        if not isfinite(seconds) or seconds<0: raise ValueError("invalid elapsed interval")
        if not isfinite(self.elapsed_s+seconds) or not isfinite(self.logical_s+seconds): raise ValueError("elapsed overflow")
        self.elapsed_s+=seconds
        self.logical_s+=seconds
        self.recovery=max(0.0,self.recovery-seconds)
        if experience:
            self.memory.append(str(experience))
            self.recovery=10.0 # illustrative number only; not a human recovery prediction
        self.approvals.clear()
    def authorize(self,participant):
        if self.cancelled or participant not in self.participants: raise ValueError("authorization unavailable")
        self.approvals.add(participant)
    def revoke(self,participant):
        self.approvals.discard(participant)
    def cancel(self):
        self.cancelled=True
        self.approvals.clear()
        self.store.log("cancel",{"checkpoint":self.anchor.id,"physical_activation":False})
    def _consume(self):
        if self.cancelled or self.approvals!=self.participants: raise PermissionError("fresh dual approval required")
        if self.logical_s<=self.anchor.logical_s: raise ValueError("no positive interval")
        self.approvals.clear()
    def buffer(self,selective=False):
        self._consume()
        before=self.logical_s
        if not selective: self.memory.clear()
        self.recovery=0.0
        self.logical_s=self.anchor.logical_s
        self.passes+=1
        outcome={"mode":"selective" if selective else "full","from_s":before,
                 "to_s":self.logical_s,"simulation_elapsed_s":self.elapsed_s,
                 "memory_labels":list(self.memory),"synthetic_recovery":self.recovery,
                 "pass":self.passes,"physical_activation":False}
        self.store.log("buffer_model",outcome)
        return outcome
    def coexistence(self,earlier: Occupancy,later_center_enu_m,margin_m=0.0):
        """Model two stationary spheres during the same logical interval."""
        self._consume()
        if earlier.start_s!=self.anchor.logical_s or earlier.end_s!=self.logical_s:
            raise ValueError("earlier segment must match modeled checkpoint interval")
        later=Occupancy(earlier.actor+":later",later_center_enu_m,earlier.radius_m,
                        earlier.start_s,earlier.end_s)
        collision=conflicts(earlier,later,margin_m)
        flag="overlap" if collision else "separate_in_synthetic_model"
        outcome={"mode":"coexistence","result":flag,"earlier":earlier.actor,
                 "later":later.actor,"interval_s":[earlier.start_s,earlier.end_s],
                 "physical_destination":"unknown","physical_activation":False}
        self.store.log("coexistence_model",outcome)
        return outcome

def vgl_compare(baseline, sample, threshold_mps2):
    """Compare ordinary acceleration vectors, not locations or past occupancy."""
    base=vector(baseline); query=vector(sample)
    if not isfinite(threshold_mps2) or threshold_mps2<0:
        raise ValueError("invalid comparison threshold")
    d=dist(base,query)
    return {"difference_mps2":d,"within_threshold":d<=threshold_mps2,
            "location_verified":False,"destination_verified":False,"physical_activation":False}
