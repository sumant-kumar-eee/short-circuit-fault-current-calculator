# Short-Circuit Fault Current Calculator

A small, dependency-free Python tool for estimating three-phase
short-circuit current at a transformer secondary and checking
circuit-breaker breaking capacity.

## Formulas
- Full-load current: `I_fl = S_kVA / (sqrt(3) * V_kV)`  [A]
- Fault current: `I_sc = I_fl * 100 / %Z`
- Fault level: `S_sc = S_rated_MVA * 100 / %Z`  [MVA]
- Peak making current approx. `2.55 * I_sc` (rms symmetrical)

## Run the example
```bash
python fault_current.py
```
Example: 1000 kVA, 11/0.433 kV transformer with 5% impedance gives
about 1333 A full-load current, 26.7 kA fault current, 20 MVA fault
level, and a recommended 36 kA breaker (with 25% margin).

## Use in your own code
```python
from fault_current import FaultStudy

study = FaultStudy(transformer_kva=1000, secondary_kv=0.433,
                   percent_impedance=5)
print(study.fault_current_ka, study.fault_mva)
print(study.recommended_breaker_ka())
```

## Assumptions and limits
Bolted three-phase fault at the transformer terminals; upstream
source impedance, cable impedance and motor contribution are
neglected, so real fault current is usually lower at distant points
but motor contribution can raise it near large motors. Always verify
with a proper fault study (e.g. IEC 60909) before selecting equipment.
