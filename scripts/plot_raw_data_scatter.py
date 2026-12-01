import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/raw.csv")

fig, ax = plt.subplots(figsize=(5, 3.5))
# Select the columns to plot; df.columns lists them
df.plot(ax=ax)
fig.tight_layout()
fig.savefig("figures/raw-data-scatter.png", dpi=150)
