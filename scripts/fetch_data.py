import pandas as pd
import requests

#Importing data

url = "https://rest.uniprot.org/uniprotkb/search"
params = {
    "query": "(protein_name:kinase) AND (taxonomy_id:9606) AND (reviewed:true)",
    "fields": "accession,protein_name,protein_families,mass,length,ft_act_site",
    "format": "json",
    "size": 100
}

r = requests.get(url, params=params) #params instead of long URL to make structured
r.raise_for_status()
kinases_raw = r.json()["results"] #UniProt search API always returns entries under the fixed key "results"

#Rewriting nested dictionary returned by UniProt to flat dictionary 

rows = []
for protein in kinases_raw:
    name = protein.get("proteinDescription", {}).get("recommendedName", {}).get("fullName", {}).get("value", "Unknown")
    families = [c["texts"][0]["value"] for c in protein.get("comments", []) if c.get("commentType") == "SIMILARITY"]
    raw_family = families[0] if families else "Unclassified"
    short_family = raw_family.split(".")[-1].strip().removeprefix("Belongs to the ")
    active_sites = [f for f in protein.get("features", []) if f.get("type") == "Active site"]

    rows.append({
        "name": name,
        "protein_family": short_family,
        "molecular_mass": protein["sequence"]["molWeight"],
        "sequence_length": protein["sequence"]["length"],
        "active_sites": len(active_sites)
    })

#Saving the file

df = pd.DataFrame(rows)
df.to_csv("data/kinases.csv", index=False)
print("Data successfully uploaded.")