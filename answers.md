#Q1 What are the min, max, mean and median of kinases molecular masses and sequences lengths?
#Q2 Which are the top 3 and bottom 3 kinases by molecular mass?
#Q3 How many proteins per family, and the mean of a molecular mass per protein family?
#Q4 How many proteins have more than one active site? What % of all proteins? 
#Q5 Are two numeric columns related?
#Q6 How many proteins have a molecular mass greater than 100 kDa?
#Q7 How many families and which one is the largest?

Molecular Mass Statistics:
min      21726.0
max     236830.0
mean     79566.1
50%      69291.5
Name: molecular_mass, dtype: float64

Sequence Length Statistics:
min      196.0
max     2102.0
mean     712.0
50%      619.5
Name: sequence_length, dtype: float64
Top 3 kinases by molecular mass:
                                                name  molecular_mass
88               Phosphatidylinositol 4-kinase alpha          236830
69            Inactive tyrosine-protein kinase PEAK1          193106
9   Mitogen-activated protein kinase kinase kinase 4          181685

Bottom 3 kinases by molecular mass:
                  name  molecular_mass
8     Guanylate kinase           21726
25      UMP-CMP kinase           22222
15  Thymidylate kinase           23819
Number of proteins per family:
protein_family
AGC Ser/Thr protein kinase family                     1
ALPK subfamily                                        1
AMPK subfamily                                        1
AXL/UFO subfamily                                     1
BRK/PTK6/SIK subfamily                                1
CAMK Ser/Thr protein kinase family                    2
CDC2/CDKX subfamily                                   4
CDC5/Polo subfamily                                   1
CSK subfamily                                         2
DAP kinase subfamily                                  3
DCK/DGK family                                        2
DMPK subfamily                                        1
FAST protein kinase family                            1
GalK subfamily                                        1
MAP kinase kinase kinase subfamily                   17
MAP kinase kinase subfamily                           7
MNB/DYRK subfamily                                    1
NAD kinase family                                     1
PKC subfamily                                         3
RIO-type Ser/Thr kinase family                        1
SNF1 subfamily                                        4
SRC subfamily                                         1
STE20 subfamily                                       7
STKL subfamily                                        1
Ser/Thr protein kinase family                         2
TEC subfamily                                         3
TKL Ser/Thr protein kinase family                     1
Type III PI4K subfamily                               1
Tyr protein kinase family                             1
UMP-CMP kinase subfamily                              1
Unclassified                                          1
WEE1 subfamily                                        2
cAMP subfamily                                        1
carbohydrate kinase PfkB family                       1
choline/ethanolamine kinase family                    1
eukaryotic diacylglycerol kinase family               9
eukaryotic-type N-acetylglucosamine kinase family     1
fructosamine kinase family                            1
guanylate kinase family                               1
inositol phosphokinase (IPK) family                   2
phosphoglycerate kinase family                        1
protein kinase superfamily                            2
pyridoxine kinase family                              1
pyruvate kinase family                                1
thymidylate kinase family                             1
dtype: int64

Mean molecular mass per protein family:
protein_family
AGC Ser/Thr protein kinase family                     54190.0
ALPK subfamily                                       138861.0
AMPK subfamily                                        84902.0
AXL/UFO subfamily                                     96905.0
BRK/PTK6/SIK subfamily                                51834.0
CAMK Ser/Thr protein kinase family                    51608.5
CDC2/CDKX subfamily                                   50213.5
CDC5/Polo subfamily                                   71629.0
CSK subfamily                                         53586.5
DAP kinase subfamily                                  47146.0
DCK/DGK family                                        31287.5
DMPK subfamily                                        69385.0
FAST protein kinase family                            61104.0
GalK subfamily                                        50378.0
MAP kinase kinase kinase subfamily                   112962.2
MAP kinase kinase subfamily                           43794.0
MNB/DYRK subfamily                                    69198.0
NAD kinase family                                     49228.0
PKC subfamily                                        105129.3
RIO-type Ser/Thr kinase family                        63283.0
SNF1 subfamily                                        78044.5
SRC subfamily                                         58254.0
STE20 subfamily                                      117383.1
STKL subfamily                                        40050.0
Ser/Thr protein kinase family                         60240.5
TEC subfamily                                         69790.0
TKL Ser/Thr protein kinase family                     84632.0
Type III PI4K subfamily                              236830.0
Tyr protein kinase family                            164900.0
UMP-CMP kinase subfamily                              22222.0
Unclassified                                          59977.0
WEE1 subfamily                                        67261.0
cAMP subfamily                                        40896.0
carbohydrate kinase PfkB family                       40545.0
choline/ethanolamine kinase family                    45271.0
eukaryotic diacylglycerol kinase family              104736.9
eukaryotic-type N-acetylglucosamine kinase family     37376.0
fructosamine kinase family                            35171.0
guanylate kinase family                               21726.0
inositol phosphokinase (IPK) family                   48326.5
phosphoglycerate kinase family                        44796.0
protein kinase superfamily                           123619.0
pyridoxine kinase family                              35102.0
pyruvate kinase family                                61830.0
thymidylate kinase family                             23819.0
Name: molecular_mass, dtype: float64
Number of proteins with more than one active site: 1
Percentage of proteins with more than one active site: 1.00%
Correlation between molecular mass and sequence length: 0.999
Number of proteins with molecular mass greater than 100 kDa: 26
Number of protein families: 45
Largest protein family: MAP kinase kinase kinase subfamily