from pathlib import Path
import pandas as pd

folder = Path("output_1")

bagian = []
for file in sorte(folder.glob("royalti_*.xlsx")):
    bagian.append(pd.read_excel(file))
    
df = pd.concat(bagian, igonore_index=True)
print(len(df), round(df["amount"].sum(), 2))

  