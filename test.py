import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Name": ["A", "B", "C", "D"],
    "Score": [85, 92, 78, 96],
}

df = pd.DataFrame(data)

print(df)
print("\nAverage Score:", np.mean(df["Score"]))