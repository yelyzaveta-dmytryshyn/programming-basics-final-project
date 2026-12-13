import pandas as pd
from load_data import load_data

df = load_data()

print("\nQ1 What are the min, max, mean and median of kinases molecular masses and sequences lengths?\n")

molecular_mass_stats = df.describe()["molecular_mass"].round(1)
sequence_length_stats = df.describe()["sequence_length"].round(1)
print("Molecular Mass Statistics:")
print(molecular_mass_stats[['min', 'max', 'mean', '50%']])
print("\nSequence Length Statistics:")
print(sequence_length_stats[['min', 'max', 'mean', '50%']])

print("\nQ2 Which are the top 3 and bottom 3 kinases by molecular mass?\n")

top_mass_3 = df.sort_values("molecular_mass", ascending=False).head(3)
bottom_mass_3 = df.sort_values("molecular_mass", ascending=True).head(3)
print("Top 3 kinases by molecular mass:")
print(top_mass_3[['name', 'molecular_mass']])
print("\nBottom 3 kinases by molecular mass:")
print(bottom_mass_3[['name', 'molecular_mass']])

print("\nQ3 How many proteins per family, and the mean of a molecular mass per protein family?\n")

family_counts = df.groupby('protein_family').size()
family_mass_mean = df.groupby('protein_family')['molecular_mass'].mean().round(1)
print("Number of proteins per family:")
print(family_counts)
print("\nMean molecular mass per protein family:")
print(family_mass_mean)

print("\nQ4 How many proteins have more than one active site? What % of all proteins? \n")

many_active_sites = df[df['active_sites'] > 1]
percentage_sites = (len(many_active_sites) / len(df)) * 100
print(f"Number of proteins with more than one active site: {len(many_active_sites)}")
print(f"Percentage of proteins with more than one active site: {percentage_sites:.2f}%")

print("\nQ5 Are two numeric columns related?\n")

correlation = df['molecular_mass'].corr(df['sequence_length']).round(3)
print(f"Correlation between molecular mass and sequence length: {correlation}")

print("\nQ6 How many proteins have a molecular mass greater than 100 kDa?\n")

high_mass_proteins = df[df['molecular_mass'] > 100000]
print(f"Number of proteins with molecular mass greater than 100 kDa: {len(high_mass_proteins)}")

print("\nQ7 How many families and which one is the largest?\n")

def families_analysis():
    families_number = df['protein_family'].nunique()
    largest_family = df['protein_family'].value_counts().idxmax()
    return families_number, largest_family

families_count, largest_family_name = families_analysis()
print(f"Number of protein families: {families_count}")
print(f"Largest protein family: {largest_family_name}")