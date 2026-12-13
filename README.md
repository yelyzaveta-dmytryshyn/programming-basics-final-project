Oral exam date: 18th December

How to run the project?
1. git clone the repository https://github.com/yelyzaveta-dmytryshyn/programming-basics-final-project
2. create and activate your venv inside the project folder
3. run pip install -r requirements.txt and python3 check.py to install required extensions and check the versions
4. run python3 scripts/main.py

Data 
Source: https://rest.uniprot.org/uniprotkb/search
Information about 50 kinases -- proteins that catalise reactions of phosphorylation.
The columns are
1. name of the kinase;
2. which protein family (or subfamily) it belongs to;
3. molecular mass of the protein in Da;
4. sequance length -- how many amino acids 1 protein consist of;
5. how many active sites it has.

The questions
Please, find the answers to all 7 questions in the results folder answers.txt, as the text was too long.

Conclutions
Uniprot loads data that is most relevant to the request if we use "search" tool.
We loaded informations (name, family, molecular mass, sequance length, active sites number) about 100 kinases from search.
100 kinases were distributed in 45 subfamilies, and most of them contained only 1 kinase.
Most of these kinases are around 50k Da. 
Only 1 kinase out of 100 has more than 1 known active site.

Problems
The hardest parts were fetching the data from UniProt. To solve this I asked AI agent to explain me how Uniprot organises API data. Turned out it is nested, so I made a loop to rewrite the information I needed into flat dictionary. Also it was hard to work with families, because there were a lot of them and their discriptions were long. I cutted it to subfamily names, as we already searched for kinases and know that all fetched proteins should belong to kinases family.
