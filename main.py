import pandas as pd
import numpy as np
import os
from src.purification.chromatography import ChromatographySystem
from src.analysis.characterization import AnalyticalSuite

def generate_dummy_data(num_samples=1200):
    """Generates dummy protein sample data."""
    print(f"Generating data for {num_samples} samples...")
    ids = [f"SMPL_{i:04d}" for i in range(num_samples)]
    molecular_weights = np.random.normal(50000, 15000, num_samples)
    pis = np.random.uniform(4.0, 10.0, num_samples)
    tags = np.random.choice(['His-tag', 'GST-tag', 'None'], num_samples, p=[0.4, 0.3, 0.3])
    
    data = pd.DataFrame({
        'id': ids,
        'molecular_weight': molecular_weights,
        'pI': pis,
        'tag': tags,
        'purity': 0.1 # Initial purity
    })
    
    # Save raw data
    os.makedirs('data/raw', exist_ok=True)
    data.to_csv('data/raw/samples.csv', index=False)
    return data

def main():
    # 1. Data Generation / Loading
    if not os.path.exists('data/raw/samples.csv'):
        raw_data = generate_dummy_data(1250)
    else:
        raw_data = pd.read_csv('data/raw/samples.csv')

    # 2. Purification Workflow
    chroma_system = ChromatographySystem()
    chroma_system.load_samples(raw_data)

    # Step 1: Affinity Chromatography
    df_affinity = chroma_system.run_affinity_chromatography(target_tag='His-tag')
    
    # Step 2: Ion Exchange Chromatography
    # Assuming we want to purify proteins with pI far from 7.4
    df_iex = chroma_system.run_ion_exchange(ph=7.4)
    
    # Step 3: Size Exclusion Chromatography
    # Polishing step
    final_purified_data = chroma_system.run_size_exclusion(molecular_weight_cutoff=80000)
    
    # Save processed data
    os.makedirs('data/processed', exist_ok=True)
    final_purified_data.to_csv('data/processed/purified_samples.csv', index=False)
    print("Purification workflow complete. Data saved.")

    # 3. Analytical Characterization
    print("\nStarting Analytical Characterization...")
    # Convert DataFrame back to list of dicts for the suite, or update suite to handle DF
    # The current implementation of AnalyticalSuite expects a list of dicts or similar iterable
    # Let's pass the records from the dataframe
    
    analysis_suite = AnalyticalSuite(final_purified_data.to_dict('records'))
    
    # Electrophoresis
    sds_page_results = analysis_suite.run_electrophoresis()
    print("SDS-PAGE Analysis Sample:")
    print(sds_page_results.head())
    
    # Mass Spectrometry
    mass_spec_results = analysis_suite.run_mass_spectrometry()
    print("Mass Spec Analysis Sample:")
    print(mass_spec_results.head())
    
    # Save analysis results
    sds_page_results.to_csv('data/processed/sds_page_results.csv', index=False)
    mass_spec_results.to_csv('data/processed/mass_spec_results.csv', index=False)
    print("Analysis complete. Results saved.")

if __name__ == "__main__":
    main()
