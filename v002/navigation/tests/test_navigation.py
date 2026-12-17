import math
import random
import sqlite3
import tempfile
import unittest
from pathlib import Path
from gpl01.coordinates import *
from gpl01.checkpoints import Checkpoint, Store, normalized_utc
from gpl01.simulation import Simulation, Occupancy, conflicts, vgl_compare
from gpl01.planning import plan_destination

def cp(source="synthetic"):
    return Checkpoint("c","2026-12-17T06:00:00-06:00",0,Geodetic(23,40,100),
                      (0,0,0),(2,0,0,0),1,source)

class CoordinateTests(unittest.TestCase):
    def vector_close(self,a,b,delta=1e-6):
        for x,y in zip(a,b): self.assertAlmostEqual(x,y,delta=delta)
    def test_equator(self):
        self.vector_close(geodetic_to_ecef(Geodetic(0,0,0)),(A,0,0))
    def test_90_longitude(self):
        self.vector_close(geodetic_to_ecef(Geodetic(0,90,0)),(0,A,0))
    def test_poles(self):
        for sign in (-1,1):
            result=ecef_to_geodetic((0,0,sign*(B+20)))
            self.assertEqual(result.lat_deg,sign*90)
            self.assertAlmostEqual(result.h_m,20,places=6)
    def test_roundtrip_grid(self):
        rng=random.Random(1001)
        for _ in range(1000):
            p=Geodetic(rng.uniform(-89.999,89.999),rng.uniform(-180,180),rng.uniform(-500,3e7))
            r=ecef_to_geodetic(geodetic_to_ecef(p))
            self.assertAlmostEqual(r.lat_deg,p.lat_deg,delta=1e-9)
            self.assertAlmostEqual(r.lon_deg,p.lon_deg,delta=1e-9)
            self.assertAlmostEqual(r.h_m,p.h_m,delta=1e-6)
    def test_height_boundaries(self):
        for h in [-10000,1e8]:
            for latitude in [-90,-45,0,45,90]:
                r=ecef_to_geodetic(geodetic_to_ecef(Geodetic(latitude,0,h)))
                self.assertAlmostEqual(r.h_m,h,delta=1e-6)
    def test_local_basis_equator(self):
        self.vector_close(enu_to_ecef((1,2,3),Geodetic(0,0,0)),(A+3,1,2))
    def test_enu_roundtrip(self):
        for p in (Geodetic(0,0,0),Geodetic(-50,179.9,1000),Geodetic(89.999,0,0)):
            self.vector_close(ecef_to_enu(enu_to_ecef((5,6,7),p),p),(5,6,7))
    def test_enu_origin(self):
        p=Geodetic(10,10,1)
        self.vector_close(ecef_to_enu(geodetic_to_ecef(p),p),(0,0,0))
    def test_inertial_example(self):
        xyz=(A,0,0)
        t=math.pi/(2*OMEGA_NOMINAL)
        self.vector_close(ecef_to_demo_inertial(xyz,t),(0,A,0))
        self.vector_close(demo_inertial_to_ecef(ecef_to_demo_inertial(xyz,t),t),xyz)
    def test_rot_preserves_norm(self):
        self.assertAlmostEqual(math.hypot(*rotate_z((5,6,7),.9)),math.hypot(5,6,7))
    def test_quaternion(self):
        self.assertEqual(quaternion_normalized((2,0,0,0)),(1,0,0,0))
        with self.assertRaises(ValueError): quaternion_normalized((0,0,0,0))
    def test_invalid(self):
        for p in [(91,0,0),(0,181,0),(0,0,float("nan"))]:
            with self.assertRaises(ValueError): Geodetic(*p)
        with self.assertRaises(ValueError): ecef_to_geodetic((0,0,0))
        with self.assertRaises(ValueError): vector((1,2))
        with self.assertRaises(ValueError): rotate_z((1,2,3),float("inf"))

class DatabaseTests(unittest.TestCase):
    def test_timestamp(self):
        self.assertEqual(cp().observed_utc,"2026-12-17T12:00:00Z")
        with self.assertRaises(ValueError): normalized_utc("2026-12-17T00:00:00")
    def test_roundtrip_reopen(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"checkpoints.db"
            with Store(path) as s: s.add(cp()); s.log("test",{"synthetic":True})
            with Store(path) as s:
                self.assertEqual(s.get("c"),cp())
                self.assertEqual(s.events(),[(1,"test",{"synthetic":True})])
    def test_duplicate(self):
        with Store(":memory:") as s:
            s.add(cp())
            with self.assertRaises(sqlite3.IntegrityError): s.add(cp())
            self.assertEqual(s.get("c"),cp())
    def test_missing(self):
        with Store(":memory:") as s:
            with self.assertRaises(KeyError): s.get("missing")
    def test_corruption(self):
        with Store(":memory:") as s:
            s.add(cp())
            s.db.execute("UPDATE checkpoints SET payload='wrong'")
            with self.assertRaisesRegex(ValueError,"digest"): s.get("c")
    def test_invalid_schema(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"db"
            with sqlite3.connect(path) as s: s.execute("PRAGMA user_version=99")
            with self.assertRaises(ValueError): Store(path)
    def test_nonfinite_uncertainty(self):
        with self.assertRaises(ValueError): Checkpoint("c","2026-12-17T12:00:00Z",0,Geodetic(0,0,0),(0,0,0),(1,0,0,0),float("nan"))

class PlanningTests(unittest.TestCase):
    def test_destination(self):
        a=Checkpoint("now","2026-12-17T12:00:30Z",30,Geodetic(0,0,0),(0,0,0),(1,0,0,0),3)
        b=Checkpoint("then","2026-12-17T12:00:00Z",0,Geodetic(0,0,2),(0,0,0),(1,0,0,0),4)
        plan=plan_destination(a,b)
        self.assertEqual(plan["relative_enu_m"],(0,0,2))
        self.assertEqual(plan["utc_label_difference_s"],-30)
        self.assertEqual(plan["logical_difference_s"],-30)
        self.assertEqual(plan["position_sigma_independent_m"],5)
        self.assertEqual(plan["physical_destination"],"unknown")
        self.assertFalse(plan["physical_activation"])

class SimulationTests(unittest.TestCase):
    def setUp(self):
        self.store=Store(":memory:")
        self.addCleanup(self.store.close)
        self.store.add(cp())
        self.s=Simulation(self.store,"c")
    def authorize(self):
        self.s.authorize("A"); self.s.authorize("B")
    def test_buffer_selective(self):
        self.s.advance(30,"event")
        self.authorize()
        out=self.s.buffer(selective=True)
        self.assertEqual(out["memory_labels"],["event"])
        self.assertEqual(out["to_s"],0)
        self.assertEqual(out["simulation_elapsed_s"],30)
        self.assertFalse(out["physical_activation"])
    def test_full_buffer(self):
        self.s.advance(30,"event"); self.authorize()
        self.assertEqual(self.s.buffer()["memory_labels"],[])
    def test_repeat_fresh_authorization(self):
        self.s.advance(10); self.authorize(); self.s.buffer()
        self.s.advance(10)
        with self.assertRaises(PermissionError): self.s.buffer()
        self.authorize(); out=self.s.buffer()
        self.assertEqual(out["simulation_elapsed_s"],20)
        self.assertEqual(out["pass"],2)
    def test_revocation(self):
        self.s.advance(5); self.authorize(); self.s.revoke("B")
        with self.assertRaises(PermissionError): self.s.buffer()
    def test_cancellation(self):
        self.s.advance(5); self.authorize(); self.s.cancel()
        with self.assertRaises(PermissionError): self.s.buffer()
        with self.assertRaises(ValueError): self.s.authorize("A")
        with self.assertRaises(RuntimeError): self.s.advance(1)
    def test_advance_revokes(self):
        self.authorize(); self.s.advance(5)
        with self.assertRaises(PermissionError): self.s.buffer()
    def test_single_approval(self):
        self.s.advance(5); self.s.authorize("A")
        with self.assertRaises(PermissionError): self.s.buffer()
    def test_zero_interval(self):
        self.authorize()
        with self.assertRaises(ValueError): self.s.buffer()
    def test_no_real_sensor_source(self):
        with Store(":memory:") as s:
            s.add(cp("ordinary_sensor"))
            with self.assertRaises(ValueError): Simulation(s,"c")
    def test_coexistence_collision(self):
        self.s.advance(10); self.authorize()
        out=self.s.coexistence(Occupancy("A",(0,0,0),.5,0,10),(.5,0,0))
        self.assertEqual(out["result"],"overlap")
        self.assertEqual(out["physical_destination"],"unknown")
    def test_coexistence_separation(self):
        self.s.advance(10); self.authorize()
        out=self.s.coexistence(Occupancy("A",(0,0,0),.5,0,10),(2,0,0),.1)
        self.assertEqual(out["result"],"separate_in_synthetic_model")
        self.assertFalse(out["physical_activation"])
    def test_time_interval_touching(self):
        self.assertFalse(conflicts(Occupancy("A",(0,0,0),1,0,10),Occupancy("B",(0,0,0),1,10,20)))
    def test_sphere_boundary_and_margin(self):
        a=Occupancy("A",(0,0,0),1,0,10); b=Occupancy("B",(2.1,0,0),1,0,10)
        self.assertFalse(conflicts(a,b)); self.assertTrue(conflicts(a,b,.2))
    def test_wrong_interval(self):
        self.s.advance(10); self.authorize()
        with self.assertRaises(ValueError): self.s.coexistence(Occupancy("A",(0,0,0),1,0,9),(2,0,0))
    def test_vgl_not_location(self):
        result=vgl_compare((0,0,9.8),(0,0,9.8),.01)
        self.assertTrue(result["within_threshold"])
        self.assertFalse(result["location_verified"])
        self.assertFalse(result["destination_verified"])
        self.assertFalse(result["physical_activation"])
    def test_vgl_threshold(self):
        self.assertFalse(vgl_compare((0,0,9.8),(0,0,9.9),.02)["within_threshold"])
    def test_elapsed_overflow(self):
        self.s.advance(1e308)
        with self.assertRaises(ValueError): self.s.advance(1e308)
    def test_nonfinite(self):
        with self.assertRaises(ValueError): self.s.advance(float("nan"))
        with self.assertRaises(ValueError): Occupancy("A",(0,0,0),float("nan"),0,10)

if __name__=="__main__": unittest.main()
