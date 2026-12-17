"""Run a synthetic, non-hardware demonstration."""
import argparse
import json
from .coordinates import Geodetic, geodetic_to_ecef, enu_to_ecef, ecef_to_enu
from .checkpoints import Checkpoint, Store
from .simulation import Simulation, Occupancy, vgl_compare
from .planning import plan_destination

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",default=":memory:",help="new demo database; default in-memory")
    args=p.parse_args()
    origin=Geodetic(0,0,0) # synthetic equatorial reference, not a user location
    cp=Checkpoint("DEMO-01","2026-12-17T12:00:00Z",0,origin,(0,0,0),(1,0,0,0),3)
    with Store(args.db) as db:
        db.add(cp)
        s=Simulation(db,cp.id)
        s.advance(30,"synthetic experience")
        for participant in ("A","B"): s.authorize(participant)
        buffer=s.buffer(selective=True)
        s.advance(30)
        for participant in ("A","B"): s.authorize(participant)
        coexist=s.coexistence(Occupancy("actor-A",(0,0,0),.5,0,30),(2,0,0),.25)
        current=Checkpoint("DEMO-02","2026-12-17T12:00:30Z",30,Geodetic(0,0,2),(0,0,0),(1,0,0,0),4)
        db.add(current)
        report={"destination_comparison":plan_destination(current,cp),"provenance":"synthetic only","origin_ecef_m":geodetic_to_ecef(origin),
                "enu_roundtrip_m":ecef_to_enu(enu_to_ecef((2,3,4),origin),origin),
                "buffer":buffer,"coexistence":coexist,
                "vgl":vgl_compare((0,0,9.8),(0,0,9.81),.02),
                "events":db.events(),"physical_activation":False}
        print(json.dumps(report,indent=2))
if __name__=="__main__": main()
