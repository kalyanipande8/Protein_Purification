import pandas as pd
import numpy as np

class ChromatographySystem:
    def __init__(self):
        self.samples = []

    def load_samples(self, sample_data):
        """
        Load a list of samples.
        sample_data: List of dictionaries or a DataFrame containing sample info.
        """
        if isinstance(sample_data, pd.DataFrame):
            self.samples = sample_data.to_dict('records')
        else:
            self.samples = sample_data
        print(f"Loaded {len(self.samples)} samples.")

    def run_affinity_chromatography(self, target_tag='His-tag'):
        """
        Simulate Affinity Chromatography.
        Filters samples based on the presence of a specific tag.
        """
        print(f"Running Affinity Chromatography (Target: {target_tag})...")
        purified = []
        for sample in self.samples:
            # Simulate binding efficiency
            if sample.get('tag') == target_tag:
                sample['purity'] = sample.get('purity', 0) + 0.4 # Increase purity
                sample['step'] = 'Affinity'
                purified.append(sample)
        
        self.samples = purified
        print(f"Retained {len(self.samples)} samples after Affinity Chromatography.")
        return pd.DataFrame(self.samples)

    def run_ion_exchange(self, ph=7.4, salt_gradient=True):
        """
        Simulate Ion Exchange Chromatography.
        Separates based on charge (pI).
        """
        print(f"Running Ion Exchange Chromatography (pH: {ph})...")
        purified = []
        for sample in self.samples:
            pI = sample.get('pI', 7.0)
            # Simple simulation: if pI is significantly different from pH, it binds
            if abs(pI - ph) > 0.5:
                sample['purity'] = min(1.0, sample.get('purity', 0) + 0.3)
                sample['step'] = 'Ion Exchange'
                purified.append(sample)
        
        self.samples = purified
        print(f"Retained {len(self.samples)} samples after Ion Exchange.")
        return pd.DataFrame(self.samples)

    def run_size_exclusion(self, molecular_weight_cutoff=100000):
        """
        Simulate Size Exclusion Chromatography.
        Separates based on molecular weight.
        """
        print(f"Running Size Exclusion Chromatography (MW Cutoff: {molecular_weight_cutoff} Da)...")
        purified = []
        for sample in self.samples:
            mw = sample.get('molecular_weight', 50000)
            if mw < molecular_weight_cutoff:
                sample['purity'] = min(1.0, sample.get('purity', 0) + 0.2)
                sample['step'] = 'Size Exclusion'
                purified.append(sample)
        
        self.samples = purified
        print(f"Retained {len(self.samples)} samples after Size Exclusion.")
        return pd.DataFrame(self.samples)
