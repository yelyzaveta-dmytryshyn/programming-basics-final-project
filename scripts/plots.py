import pandas as pd
import matplotlib.pyplot as plt
from load_data import load_data

df = load_data()

#Bar chart: number of proteins in each protein family

families = df.groupby('protein_family').size()
families_counts = families.sort_values()

fig, ax = plt.subplots(figsize=(10, len(families_counts) * 0.35))            
ax.barh(families_counts.index, families_counts.values, color='palevioletred', edgecolor='mediumvioletred')   
ax.set_xlabel("Protein Family")    
ax.set_ylabel("Number of Proteins")
ax.set_title("Protein Families Distribution")
fig.savefig("results/protein_families.png", dpi=300, bbox_inches="tight")  

print("Bar graph is ready!")

#Histogram: distribution of molecular masses

plt.figure(figsize=(10, 6))
plt.hist(df['molecular_mass'], bins=20, color='palegreen', edgecolor='darkseagreen')
plt.xlabel("Molecular Mass (Da)")
plt.ylabel("Frequency")
plt.title("Distribution of Molecular Masses")
plt.savefig("results/molecular_masses.png", dpi=300, bbox_inches="tight")

print("Histogram is ready!")

#Scatter plot: relationship between molecular mass and sequence length

plt.figure(figsize=(10, 6))
plt.scatter(df['molecular_mass'], df['sequence_length'], alpha=0.7, color='cornflowerblue', edgecolor='royalblue')
plt.xlabel("Molecular Mass (Da)")
plt.ylabel("Sequence Length (aa)")
plt.title("Molecular Mass vs Sequence Length")
plt.savefig("results/mass_vs_length.png", dpi=300, bbox_inches="tight") 

print("Scatter plot is ready!")