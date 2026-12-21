# Initial computational benchmark results
21 December 2026. Working research note, not peer reviewed.

Eleven Python unittest checks passed in a local execution. These are analytic and classical software checks, not physical experiments. The tested script is supplied separately with the research session; this note records its results.

| Test | Expected and observed |
|---|---|
| CNOT inverse | All four binary inputs recovered |
| Selective rollback | world=0, protected memory=3 |
| Proper time | 10 s at 0.6c gives 8 s |
| Invalid speed | beta=1 rejected |
| MPBR mass | 100 cm³ at 1 g/cm³ gives 80 g water, 15 g glucose, 5 g cellulose |
| Invalid composition | fractions summing to 0.8 rejected |
| Replication | source and destination records retained |
| Transfer | destination record retained, source removed |
| Collision | occupied destination rejected |
| Fidelity | depolarizing parameter 0.1 gives 0.95 |
| Rest energy | 0.1 kg corresponds to 2.496542163 TWh |

The Prestige motivates distinguishing copy from move; Galaxy Quest motivates protected memory during rollback; Star Trek motivates composition-aware patterns. All are fictional analogies only.

Limitations: no quantum circuit was executed, no material was fabricated, no physical displacement was attempted. The fidelity check evaluates an analytic formula. Record transfer is not matter transport. The rollback test does not verify cross-boundary physical correlations. The mass example is synthetic, not measured food composition. Next: independent tests, volumetric phantoms, uncertainty propagation and explicit quantum channel simulation.
