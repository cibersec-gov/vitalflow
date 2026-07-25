import pandas as pd
from pathlib import Path

csv_dir = Path("data/synthea/output/csv")

# Lista de arquivos pra inspecionar
files_to_inspect = ["patients.csv", "encounters.csv", "medications.csv", "conditions.csv"]

for filename in files_to_inspect:
    filepath = csv_dir / filename
    if filepath.exists():
        print(f"\n{'='*60}")
        print(f"📄 {filename}")
        print(f"{'='*60}")
        
        df = pd.read_csv(filepath)
        print(f"Shape: {df.shape[0]} linhas, {df.shape[1]} colunas")
        print(f"\nColunas:")
        for col in df.columns:
            print(f"  - {col}")
        
        print(f"\nPrimeiras 2 linhas:")
        print(df.head(2).to_string())
    else:
        print(f"❌ {filename} não encontrado")
