"""Classical and analytic benchmarks; no physical displacement implied."""
import math
import unittest
from copy import deepcopy

def rollback(current, checkpoint, protected):
    return {**deepcopy(checkpoint), **{k: deepcopy(current[k]) for k in protected}}

def proper_time(t, beta):
    if not 0 <= abs(beta) < 1 or t < 0: raise ValueError('invalid interval')
    return t * math.sqrt(1-beta**2)

def material(volume_cm3, density, fractions):
    if not all(math.isfinite(x) and x >= 0 for x in [volume_cm3,density,*fractions.values()]) or not math.isclose(sum(fractions.values()),1): raise ValueError('invalid composition')
    return {k:volume_cm3*density*v for k,v in fractions.items()}

def transfer(records, source, destination, copy=False):
    if source not in records or destination in records: raise ValueError('invalid lock')
    result=deepcopy(records)
    result[destination]=deepcopy(result[source])
    if not copy: del result[source]
    return result

def fidelity(p):
    if not 0 <= p <= 1: raise ValueError('invalid probability')
    return 1-p/2

class Benchmarks(unittest.TestCase):
    def test_inverse(self):
        for a in (0,1):
            for b in (0,1): self.assertEqual((a,(b^a)^a),(a,b))
    def test_backtrack(self):
        self.assertEqual(rollback({'world':9,'memory':3},{'world':0,'memory':0},{'memory'}),{'world':0,'memory':3})
    def test_time(self): self.assertAlmostEqual(proper_time(10,.6),8)
    def test_invalid_speed(self): self.assertRaises(ValueError,proper_time,10,1)
    def test_material(self): self.assertEqual(material(100,1,{'water':.8,'glucose':.15,'cellulose':.05}),{'water':80,'glucose':15,'cellulose':5})
    def test_bad_composition(self): self.assertRaises(ValueError,material,100,1,{'water':.8})
    def test_replication(self): self.assertEqual(transfer({'a':1},'a','b',True),{'a':1,'b':1})
    def test_transfer(self): self.assertEqual(transfer({'a':1},'a','b'),{'b':1})
    def test_collision(self): self.assertRaises(ValueError,transfer,{'a':1,'b':2},'a','b')
    def test_fidelity(self): self.assertAlmostEqual(fidelity(.1),.95)
    def test_energy(self): self.assertAlmostEqual(.1*299792458**2/3.6e15,2.496542163157827,places=8)

if __name__=='__main__': unittest.main(verbosity=2)
