"""Three-phase short-circuit (fault) current calculator.

For a transformer feeding a bolted three-phase fault, neglecting
upstream source impedance and cable impedance:
    Full-load current  I_fl = S_kVA / (sqrt(3) * V_kV)          [A]
    Fault current      I_sc = I_fl * 100 / %Z                   [A]
    Fault level        S_sc = S_rated_MVA * 100 / %Z            [MVA]
    Peak (making) current approx. 2.55 * I_sc (rms symmetrical)
A breaker is adequate only if its rated breaking capacity (kA)
exceeds I_sc, with margin for motor contribution and future growth.
"""
import math
from dataclasses import dataclass

STANDARD_BREAKING_KA = (10, 16, 25, 36, 50, 65, 80, 100)


@dataclass
class FaultStudy:
    transformer_kva: float
    secondary_kv: float
    percent_impedance: float

    def __post_init__(self):
        if min(self.transformer_kva, self.secondary_kv,
               self.percent_impedance) <= 0:
            raise ValueError('Rating, voltage and %Z must be positive.')

    @property
    def full_load_current_a(self):
        return self.transformer_kva / (math.sqrt(3) * self.secondary_kv)

    @property
    def fault_current_ka(self):
        return self.full_load_current_a * 100 / self.percent_impedance / 1000

    @property
    def fault_mva(self):
        return self.transformer_kva / 1000 * 100 / self.percent_impedance

    @property
    def peak_making_current_ka(self):
        return 2.55 * self.fault_current_ka

    def recommended_breaker_ka(self, margin=1.25):
        """Smallest standard breaking capacity above fault kA * margin."""
        needed = self.fault_current_ka * margin
        for rating in STANDARD_BREAKING_KA:
            if rating >= needed:
                return rating
        raise ValueError('Fault level exceeds standard breaker ratings.')


if __name__ == '__main__':
    # Example: 1000 kVA, 11/0.433 kV transformer, 5% impedance
    study = FaultStudy(transformer_kva=1000, secondary_kv=0.433,
                       percent_impedance=5)
    print(f'Full-load current : {study.full_load_current_a:.1f} A')
    print(f'Fault current     : {study.fault_current_ka:.2f} kA rms')
    print(f'Fault level       : {study.fault_mva:.1f} MVA')
    print(f'Peak making curr. : {study.peak_making_current_ka:.2f} kA')
    print(f'Recommended breaker breaking capacity: '
          f'{study.recommended_breaker_ka()} kA')
