import pandas as pd
import numpy as np

class AnalyticalSuite:
    def __init__(self, samples):
        self.samples = samples

    def run_electrophoresis(self):
        """
        Simulate SDS-PAGE Electrophoresis.
        Returns estimated molecular weights and purity checks.
        """
        print("Running SDS-PAGE Electrophoresis analysis...")
        results = []
        for sample in self.samples:
            # Simulate band detection
            mw = sample.get('molecular_weight', 0)
            purity = sample.get('purity', 0)
            
            # Add some noise to simulate experimental error
            observed_mw = mw * np.random.normal(1.0, 0.05)
            
            results.append({
                'sample_id': sample.get('id'),
                'observed_mw': observed_mw,
                'band_clarity': 'High' if purity > 0.8 else 'Medium'
            })
        return pd.DataFrame(results)

    def run_mass_spectrometry(self):
        """
        Simulate Mass Spectrometry for protein modifications.
        """
        print("Running Mass Spectrometry analysis...")
        results = []
        modifications_db = ['Phosphorylation', 'Glycosylation', 'Acetylation', 'None']
        
        for sample in self.samples:
            # Simulate finding modifications
            has_mod = np.random.choice([True, False], p=[0.3, 0.7])
            mod = np.random.choice(modifications_db) if has_mod else 'None'
            
            mass_shift = 0
            if mod == 'Phosphorylation': mass_shift = 80.0
            elif mod == 'Glycosylation': mass_shift = 162.0
            elif mod == 'Acetylation': mass_shift = 42.0
            
            results.append({
                'sample_id': sample.get('id'),
                'identified_modification': mod,
                'mass_shift_da': mass_shift,
                'sequence_coverage': np.random.uniform(60, 95) # % coverage
            })
        return pd.DataFrame(results)
