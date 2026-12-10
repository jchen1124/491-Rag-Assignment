# Question 3Bd — Complete hypothesis selection and evidence appendix

All 30 entity pairs, from comparison.json. P = positive_correlate; N = negative_correlate; S = stimulate; I = inhibit; NR = no_relation.
The scores are method-specific, not calibrated probabilities. Ties select the first candidate in the fixed candidate order. Evidence labels (support, attack, neutral) are from the QBAF verifier, not independent human judgments or individual Text RAG classifications. Text RAG uses only the article passages; KnowHD uses both evidence types and its own binary claim labels. The original comparison.json retains the full passages and graph records.

| ID | Entity pair | Text RAG | KnowHD | QBAF–QuEM |
|---:|---|---|---|---|
| 1 | hypogenitalism / MSTN | stimulate | stimulate | stimulate |
| 2 | PD0166285 / PKMYT1 | positive_correlate | positive_correlate | negative_correlate |
| 3 | osocimab / FXI | positive_correlate | positive_correlate | positive_correlate |
| 4 | FSHR-1 / unc-10 | positive_correlate | negative_correlate | negative_correlate |
| 5 | 2-acetyl-1-methylpyrrole / miR-4479 | positive_correlate | positive_correlate | positive_correlate |
| 6 | 4'-hydroxywogonin / C8a | positive_correlate | positive_correlate | positive_correlate |
| 7 | BsAb / GPRC5D | positive_correlate | positive_correlate | positive_correlate |
| 8 | celecoxib / NLRP1 | positive_correlate | positive_correlate | positive_correlate |
| 9 | JAK2 / TREM2 | positive_correlate | positive_correlate | negative_correlate |
| 10 | punicalin / IL-6 | positive_correlate | positive_correlate | positive_correlate |
| 11 | social isolation / DR4 | stimulate | stimulate | stimulate |
| 12 | DNA2 / USP50 | positive_correlate | negative_correlate | negative_correlate |
| 13 | DDX3X / PD-L1 | positive_correlate | positive_correlate | positive_correlate |
| 14 | metformin / miR-151a | positive_correlate | positive_correlate | positive_correlate |
| 15 | K3 / PKR | positive_correlate | positive_correlate | negative_correlate |
| 16 | SIN / BAP1 | stimulate | inhibit | inhibit |
| 17 | 4,15-epoxy-8 beta-hydroxyasterolide / Nacad | positive_correlate | positive_correlate | positive_correlate |
| 18 | belzutifan / PD-1 | positive_correlate | positive_correlate | positive_correlate |
| 19 | spesolimab / IL-17 | positive_correlate | negative_correlate | negative_correlate |
| 20 | cedrol / acetylcholinesterase | positive_correlate | positive_correlate | positive_correlate |
| 21 | dextran sulfate sodium / AMPK | positive_correlate | negative_correlate | negative_correlate |
| 22 | prebiotics / IL-17 | positive_correlate | negative_correlate | positive_correlate |
| 23 | ascorbic acid / Klotho | positive_correlate | positive_correlate | positive_correlate |
| 24 | hepatocellular carcinoma / SLC6A13 | stimulate | stimulate | stimulate |
| 25 | Yoda1 / TGF-beta | positive_correlate | positive_correlate | positive_correlate |
| 26 | selenium / PI3K | positive_correlate | positive_correlate | positive_correlate |
| 27 | ozone / adiponectin | positive_correlate | negative_correlate | negative_correlate |
| 28 | pancreatic ductal adenocarcinoma / ACSL5 | stimulate | stimulate | stimulate |
| 29 | involuntary movements / SERGEF | stimulate | stimulate | stimulate |
| 30 | ischemia / CCL17 | stimulate | stimulate | stimulate |

## Evidence for selected hypotheses

### 1. hypogenitalism / MSTN

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| stimulate | 0.5000 (selected) | 0.4000 (selected) | 0.6245 (selected) |
| inhibit | 0.5000 | 0.4000 | 0.6125 |
| no_relation | 0.5000 | 0.0000 | 0.3053 |

**stimulate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| hypogenitalism stimulates MSTN. | 35697304 (neutral); 35812316 (neutral); 35011151 (neutral) | None | 0 |
| Hypogenitalism is characterized by underdeveloped genitalia and may involve hormonal imbalances. | 32964395 (neutral); 40840121 (neutral); 38458231 (support) | None | 1 |
| MSTN (myostatin) primarily functions in muscle development. | 35812316 (support); 39982358 (support); 39982358 (support) | None | 1 |
| MSTN has some reported effects on adipose tissue and bone growth. | 35812316 (neutral); 36816310 (neutral); 35011151 (neutral) | None | 0 |
| The direct involvement of MSTN in sexual organ development is uncertain. | 35080910 (neutral); 35812316 (neutral); 39699111 (neutral) | None | 0 |

### 2. PD0166285 / PKMYT1

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.5000 (selected) | 0.5000 |
| negative_correlate | 0.5000 | 0.0000 | 0.5779 (selected) |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| PD0166285 positively correlates with PKMYT1. | 38992067 (neutral); 39272147 (neutral); 34856993 (neutral) | None | 0 |
| The potential positive correlation between Chemical PD0166285 and Gene PKMYT1 could arise if PD0166285 acts as an agonist for PKMYT1, enhancing its activity or expression. | 40279509 (neutral); 38992067 (neutral); 39272147 (neutral) | None | 1 |

**negative_correlate — selected by QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| PD0166285 negatively correlates with PKMYT1. | 37805625 (neutral); 38992067 (neutral); 39272147 (neutral) | None | 0 |
| The potential negative correlation between Chemical PD0166285 and Gene PKMYT1 could arise if PD0166285 inhibits the expression or function of PKMYT1. | 38992067 (neutral); 37805625 (neutral); 36793346 (support) | None | 0 |
| No clear relationship might be established due to the complexity of cellular processes and the potential for other factors to influence both PD0166285's activity and PKMYT1's expression independently. | 42967475 (neutral); 38992067 (neutral); 36793346 (neutral) | None | 0 |

### 3. osocimab / FXI

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.3333 (selected) | 0.6320 (selected) |
| negative_correlate | 0.5000 | 0.3333 | 0.5692 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| osocimab positively correlates with FXI. | 37422330 (neutral); 40406075 (neutral); 39073551 (neutral) | None | 0 |
| The potential positive correlation between Chemical osocimab and Gene FXI could arise if osocimab modulates the expression or activity of FXI. | 37422330 (neutral); 40406075 (neutral); 39073551 (neutral) | None | 0 |
| This modulation might enhance the function of FXI in coagulation pathways. | 37422330 (support); 35059554 (neutral); 39073551 (support) | None | 1 |

### 4. FSHR-1 / unc-10

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 | 0.4868 |
| negative_correlate | 0.5000 | 1.0000 (selected) | 0.8977 (selected) |
| no_relation | 0.5000 | 0.0000 | 0.5054 |

**positive_correlate — selected by Text RAG**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| FSHR-1 positively correlates with unc-10. | 39662532 (neutral); 38405708 (neutral); 39561202 (neutral) | @GENE_FSHR_1 → @GENE_UNC_10: negative_correlate, 1 publication(s) (attack) | 0 |
| The potential positive correlation between Gene FSHR-1 (179381) and Gene unc-10 (180990) could be hypothesized if both genes are involved in similar biological pathways or cellular processes, such as signal transduction. | 34651050 (neutral); 38539466 (neutral); 41584454 (support) | None | 0 |

**negative_correlate — selected by KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| FSHR-1 negatively correlates with unc-10. | 41584454 (neutral); 39662532 (neutral); 38405708 (support) | @GENE_FSHR_1 → @GENE_UNC_10: negative_correlate, 1 publication(s) (support) | 1 |
| The negative correlation between Gene FSHR-1 (179381) and Gene unc-10 (180990) might arise if FSHR-1 is involved in processes that are antagonistic to those regulated by unc-10, such as reproductive functions versus muscle development or maintenance. | 38405708 (support); 39561202 (support); 33975919 (neutral) | @GENE_FSHR_1 → @GENE_UNC_10: negative_correlate, 1 publication(s) (neutral) | 1 |

### 5. 2-acetyl-1-methylpyrrole / miR-4479

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 (selected) | 0.5000 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.5000 |
| no_relation | 0.5000 | 0.0000 | 0.4167 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| 2-acetyl-1-methylpyrrole positively correlates with miR-4479. | 37941793 (neutral); 36591520 (neutral); 36591520 (neutral) | None | 0 |
| The potential positive correlation between 2-acetyl-1-methylpyrrole and miR-4479 could arise if 2-acetyl-1-methylpyrrole acts as a miRNA precursor or modulator. | 37941793 (neutral); 38514991 (neutral); 37941793 (neutral) | None | 0 |
| No clear relationship might be established due to the lack of current evidence linking these specific molecules in any known biological pathways or regulatory networks. | 33483476 (neutral); 39710713 (neutral); 41068978 (neutral) | None | 0 |

### 6. 4'-hydroxywogonin / C8a

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 (selected) | 0.5000 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.5000 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| 4'-hydroxywogonin positively correlates with C8a. | 42949541 (neutral); 41137091 (neutral); 40654434 (neutral) | None | 0 |
| The potential positive correlation between 4'-hydroxywogonin and Gene C8a could arise if 4'-hydroxywogonin acts as an activator or modulator of Gene C8a expression. | 41137091 (neutral); 42949541 (neutral); 41137091 (neutral) | None | 0 |

### 7. BsAb / GPRC5D

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 (selected) | 0.5000 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.5000 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| BsAb positively correlates with GPRC5D. | 37646658 (neutral); 37646658 (neutral); 37646658 (neutral) | None | 0 |
| The potential positive correlation between Chemical BsAb and Gene GPRC5D could arise if Chemical BsAb modulates the expression or activity of GPRC5D, possibly enhancing its function in cellular processes. | 37646658 (neutral); 37646658 (neutral); 37646658 (neutral) | None | 0 |

### 8. celecoxib / NLRP1

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.8333 (selected) | 0.7909 (selected) |
| negative_correlate | 0.5000 | 0.5000 | 0.7833 |
| no_relation | 0.5000 | 0.2500 | 0.5002 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| celecoxib positively correlates with NLRP1. | 39318060 (neutral); 39318060 (neutral); 38990306 (support) | None | 0 |
| Celecoxib inhibits cyclooxygenase-2 (COX-2). | 36408833 (support); 36408833 (neutral); 36408833 (support) | None | 1 |
| Inhibition of COX-2 could potentially modulate inflammation. | 36408833 (support); 35889496 (neutral); 39182265 (neutral) | None | 1 |
| NLRP1 is involved in inflammasome activation and cytokine production. | 38990306 (support); 38540722 (neutral); 38990306 (support) | None | 1 |
| There is a possibility that celecoxib might influence the expression or activity of NLRP1. | 38990306 (support); 38990306 (neutral); 38990306 (neutral) | None | 1 |
| The exact nature of this relationship remains uncertain. | 39707615 (support); 39182265 (neutral); 39699111 (neutral) | None | 1 |

### 9. JAK2 / TREM2

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 (selected) | 0.4800 |
| negative_correlate | 0.5000 | 0.0000 | 0.5300 (selected) |
| no_relation | 0.5000 | 0.0000 | 0.2612 |

**positive_correlate — selected by Text RAG, KnowHD**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| JAK2 positively correlates with TREM2. | 40914218 (neutral); 40914218 (neutral); 40914218 (neutral) | @GENE_JAK2 → @GENE_TREM2: positive_correlate, 1 publication(s) (support); @GENE_JAK2 → @GENE_TREM2: negative_correlate, 2 publication(s) (attack); @GENE_JAK2 → @GENE_TREM2: associate, 2 publication(s) (neutral) | 0 |
| The potential positive correlation between Gene JAK2 and Gene TREM2 could arise from their shared involvement in immune responses. | 38821351 (neutral); 35647523 (neutral); 41137091 (neutral) | None | 0 |
| JAK2 signaling might enhance the activation or expression of TREM2. | 40914218 (neutral); 40914218 (neutral); 39240442 (neutral) | @GENE_JAK2 → @GENE_TREM2: positive_correlate, 1 publication(s) (neutral); @GENE_JAK2 → @GENE_TREM2: negative_correlate, 2 publication(s) (neutral); @GENE_JAK2 → @GENE_TREM2: associate, 2 publication(s) (neutral) | 0 |

**negative_correlate — selected by QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| JAK2 negatively correlates with TREM2. | 40914218 (neutral); 40914218 (neutral); 40914218 (neutral) | @GENE_JAK2 → @GENE_TREM2: positive_correlate, 1 publication(s) (attack); @GENE_JAK2 → @GENE_TREM2: negative_correlate, 2 publication(s) (support); @GENE_JAK2 → @GENE_TREM2: associate, 2 publication(s) (neutral) | 0 |
| The potential negative correlation between Gene JAK2 and Gene TREM2 could arise from their distinct roles in different cellular pathways. | 39924494 (neutral); 37352065 (neutral); 40444707 (neutral) | None | 0 |

### 10. punicalin / IL-6

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.5000 (selected) | 0.7215 (selected) |
| negative_correlate | 0.5000 | 0.5000 | 0.7215 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| punicalin positively correlates with IL-6. | 37101633 (neutral); 37101633 (neutral); 37989892 (neutral) | None | 0 |
| Punicacin has been shown to have anti-inflammatory properties. | 37101633 (support); 36438926 (neutral); 41566999 (neutral) | None | 0 |
| Punicalin could potentially inhibit the expression or activity of IL-6. | 35889496 (support); 34925563 (neutral); 37101633 (support) | None | 1 |
| IL-6 is a key cytokine involved in inflammation. | 42277386 (support); 34440590 (neutral); 36283092 (neutral) | None | 1 |

### 11. social isolation / DR4

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| stimulate | 0.5000 (selected) | 0.3333 (selected) | 0.5833 (selected) |
| inhibit | 0.5000 | 0.0000 | 0.5000 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**stimulate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| social isolation stimulates DR4. | 41006987 (neutral); 35728529 (neutral); 39935264 (neutral) | None | 0 |
| Chronic social isolation can induce stress responses. | 39935264 (support); 41006987 (neutral); 37342271 (neutral) | None | 1 |
| Stress responses might upregulate immune-related genes like DR4. | 35874614 (neutral); 35435592 (neutral); 39596886 (neutral) | None | 0 |

### 12. DNA2 / USP50

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 | 0.3750 |
| negative_correlate | 0.5000 | 0.7500 (selected) | 0.7521 (selected) |
| no_relation | 0.5000 | 0.0000 | 0.3694 |

**positive_correlate — selected by Text RAG**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| DNA2 positively correlates with USP50. | 39284827 (neutral); 38260523 (neutral); 40837225 (neutral) | @GENE_DNA2 → @GENE_USP50: negative_correlate, 2 publication(s) (attack) | 0 |
| The potential positive correlation between Gene DNA2 (1763) and Gene USP50 (373509) might arise if both genes are involved in similar cellular processes, such as DNA repair or cell cycle regulation. | 42967475 (neutral); 41006713 (neutral); 40186059 (neutral) | None | 0 |

**negative_correlate — selected by KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| DNA2 negatively correlates with USP50. | 39284827 (neutral); 41404189 (neutral); 38260523 (support) | @GENE_DNA2 → @GENE_USP50: negative_correlate, 2 publication(s) (support) | 1 |
| USP50 acts as a deubiquitinating enzyme that regulates the degradation of proteins | 40702108 (support); 40702108 (support); 40702108 (support) | None | 1 |
| DNA2 is involved in DNA double-strand break repair | 41153349 (support); 33924313 (support); 40837225 (support) | None | 1 |
| Their distinct cellular roles suggest they would not directly interact or influence each other's expression levels | 34057028 (attack); 36243848 (neutral); 35225874 (neutral) | None | 0 |

### 13. DDX3X / PD-L1

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 1.0000 (selected) | 0.8470 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.3015 |
| no_relation | 0.5000 | 0.5000 | 0.5328 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| DDX3X positively correlates with PD-L1. | 38316768 (support); 38718296 (neutral); 38665824 (neutral) | None | 1 |
| The potential positive correlation between Gene DDX3X (1654) and Gene PD-L1 (29126) could arise if both genes are involved in similar cellular processes, such as immune regulation or RNA metabolism. | 35874614 (support); 35647523 (support); 35647523 (support) | None | 1 |

### 14. metformin / miR-151a

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.2500 (selected) | 0.7194 (selected) |
| negative_correlate | 0.5000 | 0.1667 | 0.6013 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| metformin positively correlates with miR-151a. | 38313262 (support); 38891870 (support); 41219999 (neutral) | None | 1 |
| Metformin influences cellular metabolism. | 36101419 (neutral); 33553880 (support); 33553880 (neutral) | None | 0 |
| Metformin can affect miRNA expression levels. | 34057028 (support); 37342271 (neutral); 40444707 (neutral) | None | 0 |
| The specific relationship between metformin and miR-151a remains uncertain. | 39641310 (neutral); 38313262 (neutral); 38891870 (neutral) | None | 0 |

### 15. K3 / PKR

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 1.0000 (selected) | 0.6974 |
| negative_correlate | 0.5000 | 0.5000 | 0.8380 (selected) |
| no_relation | 0.5000 | 0.0000 | 0.2782 |

**positive_correlate — selected by Text RAG, KnowHD**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| K3 positively correlates with PKR. | 33444388 (support); 38076952 (neutral); 39066257 (support) | None | 1 |
| The potential positive correlation between Chemical K3 and Gene PKR could arise if K3 acts as an activator of PKR, enhancing its expression or activity under certain conditions. | 38076952 (neutral); 38076952 (neutral); 38076952 (neutral) | None | 1 |

**negative_correlate — selected by QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| K3 negatively correlates with PKR. | 33444388 (neutral); 38076952 (neutral); 39066257 (support) | None | 0 |
| The potential negative correlation between Chemical K3 and Gene PKR could arise if K3 inhibits the activation of PKR, which is known to play a role in antiviral responses. | 33444388 (support); 41472221 (support); 38076952 (support) | None | 1 |

### 16. SIN / BAP1

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| stimulate | 0.5000 (selected) | 0.0000 | 0.5000 |
| inhibit | 0.5000 | 0.6667 (selected) | 0.6948 (selected) |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**stimulate — selected by Text RAG**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| SIN stimulates BAP1. | 33864322 (neutral); 33864322 (neutral); 33974643 (neutral) | None | 0 |
| BAP1 plays a crucial role in modulating key pathways affected by Disease SIN. | 37009801 (neutral); 41712014 (neutral); 34440590 (neutral) | None | 0 |

**inhibit — selected by KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| SIN inhibits BAP1. | 33864322 (neutral); 33864322 (neutral); 33974643 (neutral) | None | 0 |
| BAP1 plays a crucial role in tumor suppression | 39707615 (neutral); 37009801 (support); 41153349 (neutral) | None | 1 |
| Dysfunction of BAP1 can contribute to various diseases, including cancer | 33483476 (neutral); 41712014 (support); 37009801 (support) | None | 1 |

### 17. 4,15-epoxy-8 beta-hydroxyasterolide / Nacad

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 (selected) | 0.5833 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.5000 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| 4,15-epoxy-8 beta-hydroxyasterolide positively correlates with Nacad. | 12571906 (neutral); 11263255 (neutral); 41911226 (neutral) | None | 0 |
| The chemical modulates gene expression or activity. | 36295030 (neutral); 36995260 (neutral); 34946725 (neutral) | None | 0 |
| The modulation enhances the function of proteins encoded by Nacad. | 39970938 (support); 37488085 (neutral); 41068978 (neutral) | None | 0 |

### 18. belzutifan / PD-1

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.6667 (selected) | 0.5833 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.5000 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| belzutifan positively correlates with PD-1. | 39248780 (neutral); 42927855 (neutral); 39248780 (neutral) | None | 1 |
| The potential positive correlation between belzutifan and PD-1 could arise from their shared involvement in regulating cellular proliferation and immune responses. | 38821351 (neutral); 41089308 (neutral); 36158906 (neutral) | None | 0 |
| belzutifan targets VHL-dependent HIF stabilization, while PD-1 is involved in T-cell inhibition. | 36752726 (support); 42412171 (neutral); 42412171 (neutral) | @CHEMICAL_belzutifan → @GENE_VHL: negative_correlate, 3 publication(s) (neutral); @CHEMICAL_belzutifan → @GENE_VHL: associate, 5 publication(s) (neutral) | 1 |

### 19. spesolimab / IL-17

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 | 0.5000 |
| negative_correlate | 0.5000 | 0.2500 (selected) | 0.5481 (selected) |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| spesolimab positively correlates with IL-17. | 40260260 (neutral); 37580108 (neutral); 35790881 (neutral) | None | 0 |
| The potential positive correlation between spesolimab and IL-17 could arise if spesolimab enhances the production or activity of IL-17. | 35790881 (neutral); 40260260 (neutral); 37580108 (neutral) | None | 0 |

**negative_correlate — selected by KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| spesolimab negatively correlates with IL-17. | 40260260 (neutral); 37580108 (neutral); 35790881 (neutral) | None | 0 |
| spesolimab is known to inhibit key inflammatory pathways | 39928095 (neutral); 39928095 (neutral); 42790425 (neutral) | None | 0 |
| inhibiting key inflammatory pathways potentially reduces the production or activity of IL-17 | 35790881 (neutral); 35790881 (neutral); 37101633 (support) | None | 1 |
| a definitive relationship between spesolimab and IL-17 cannot be established without further experimental evidence | 35790881 (neutral); 33613456 (neutral); 37580108 (neutral) | None | 0 |

### 20. cedrol / acetylcholinesterase

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.5000 (selected) | 0.6730 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.5833 |
| no_relation | 0.5000 | 0.0000 | 0.2756 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| cedrol positively correlates with acetylcholinesterase. | 38668841 (neutral); 38668841 (neutral); 38668841 (neutral) | None | 0 |
| Cedrol has various biological activities including anti-inflammatory and antioxidant properties. | 36438926 (support); 38707398 (support); 38707398 (support) | None | 1 |
| Given these properties, it is plausible that cedrol could modulate acetylcholinesterase activity. | 36295030 (neutral); 40192183 (neutral); 38668841 (neutral) | None | 0 |
| The exact nature of this relationship remains uncertain. | 39707615 (support); 39182265 (neutral); 39699111 (neutral) | None | 1 |

### 21. dextran sulfate sodium / AMPK

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.3333 | 0.6653 |
| negative_correlate | 0.5000 | 0.7500 (selected) | 0.7361 (selected) |
| no_relation | 0.5000 | 0.0000 | 0.3763 |

**positive_correlate — selected by Text RAG**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| dextran sulfate sodium positively correlates with AMPK. | 40840121 (neutral); 33766052 (neutral); 39182265 (neutral) | None | 0 |
| dextran sulfate sodium's ability to modulate inflammatory responses is known | 42190407 (support); 39182265 (neutral); 39106421 (neutral) | None | 1 |
| inflammatory responses influence AMPK activation | 35797984 (neutral); 38322520 (support); 33766052 (neutral) | None | 0 |

**negative_correlate — selected by KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| dextran sulfate sodium negatively correlates with AMPK. | 40840121 (neutral); 33766052 (attack); 39182265 (neutral) | None | 0 |
| Dextran sulfate sodium (DSS) is known to induce inflammation and intestinal damage. | 42190407 (support); 40840121 (neutral); 42190407 (support) | None | 1 |
| Induction of inflammation and intestinal damage by DSS could potentially activate AMP-activated protein kinase (AMPK) through cellular stress responses. | 40840121 (neutral); 33766052 (support); 36101419 (support) | None | 1 |
| The exact nature of the interaction between DSS and AMPK remains uncertain. | 36101419 (support); 39699111 (neutral); 36101419 (support) | None | 1 |

### 22. prebiotics / IL-17

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 | 0.5747 (selected) |
| negative_correlate | 0.5000 | 0.5000 (selected) | 0.5000 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| prebiotics positively correlates with IL-17. | 42277386 (neutral); 37580108 (neutral); 42277386 (neutral) | None | 0 |
| The ability of prebiotics to modulate gut microbiota might influence the expression of IL-17. | 39596886 (neutral); 33509277 (neutral); 42277386 (support) | None | 0 |
| A direct positive correlation between chemical prebiotics and gene IL-17 remains uncertain. | 39699111 (neutral); 42277386 (neutral); 42277386 (neutral) | None | 0 |

**negative_correlate — selected by KnowHD**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| prebiotics negatively correlates with IL-17. | 42277386 (neutral); 37580108 (neutral); 42277386 (neutral) | None | 0 |
| The potential negative correlation between chemical prebiotics and gene IL-17 could arise if prebiotics modulate the gut microbiota in a way that reduces the production or activity of pro-inflammatory cytokines like those encoded by IL-17, thereby dampening immune responses. | 35790881 (neutral); 42277386 (neutral); 42277386 (neutral) | None | 1 |

### 23. ascorbic acid / Klotho

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 (selected) | 0.6199 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.5902 |
| no_relation | 0.5000 | 0.0000 | 0.3786 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| ascorbic acid positively correlates with Klotho. | 35951355 (neutral); 35951355 (neutral); 35497970 (neutral) | None | 0 |
| ascorbic acid's antioxidant properties might help protect Klotho protein function | 36707136 (neutral); 36707136 (neutral); 35951355 (support) | None | 0 |

### 24. hepatocellular carcinoma / SLC6A13

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| stimulate | 0.5000 (selected) | 0.2000 (selected) | 0.5790 (selected) |
| inhibit | 0.5000 | 0.2000 | 0.5500 |
| no_relation | 0.5000 | 0.0000 | 0.2401 |

**stimulate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| hepatocellular carcinoma stimulates SLC6A13. | 40394630 (neutral); 38780447 (neutral); 38780447 (neutral) | None | 0 |
| The SLC6A13 gene encodes a sodium-dependent neutral amino acid transporter. | 38468887 (neutral); 38468887 (neutral); 37235776 (neutral) | None | 0 |
| SLC6A13 is involved in the transport of various amino acids. | 38468887 (neutral); 38780447 (neutral); 38780447 (neutral) | None | 0 |
| SLC6A13 could influence cellular processes relevant to hepatocellular carcinoma (HCC) through amino acid metabolism. | 38780447 (support); 38250308 (neutral); 38780447 (support) | None | 1 |
| It is possible that SLC6A13 could stimulate tumor growth or proliferation in HCC. | 36755802 (neutral); 38780447 (neutral); 38316768 (neutral) | None | 0 |

### 25. Yoda1 / TGF-beta

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.0000 (selected) | 0.6250 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.4633 |
| no_relation | 0.5000 | 0.0000 | 0.3011 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| Yoda1 positively correlates with TGF-beta. | 39585648 (support); 39585648 (neutral); 41850498 (neutral) | None | 0 |
| The potential positive correlation between Chemical Yoda1 and Gene TGF-beta (TGFBR1) could arise if Yoda1 acts as an activator or modulator of TGF-beta signaling pathways, enhancing its biological effects. | 42400024 (neutral); 39585648 (neutral); 39585648 (neutral) | None | 0 |

### 26. selenium / PI3K

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 1.0000 (selected) | 0.6000 (selected) | 0.7049 (selected) |
| negative_correlate | 0.5000 | 0.0000 | 0.3633 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**positive_correlate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| selenium positively correlates with PI3K. | 41253602 (support); 41253602 (support); 36573243 (neutral) | None | 1 |
| Selenium plays a role in antioxidant defense systems. | 34305942 (neutral); 38150828 (support); 39106421 (neutral) | None | 0 |
| Selenium has been implicated in various cellular processes. | 35874614 (neutral); 36393867 (neutral); 38539466 (neutral) | None | 0 |
| PI3K is a key enzyme in signal transduction pathways. | 33934696 (neutral); 34651050 (neutral); 33934696 (neutral) | None | 1 |
| There is a possibility that selenium could influence the activity of PI3K. | 41253602 (support); 36573243 (neutral); 41253602 (support) | None | 1 |

### 27. ozone / adiponectin

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| positive_correlate | 0.5000 (selected) | 0.5000 | 0.6250 |
| negative_correlate | 0.5000 | 1.0000 (selected) | 0.7222 (selected) |
| no_relation | 0.5000 | 0.2500 | 0.5520 |

**positive_correlate — selected by Text RAG**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| ozone positively correlates with adiponectin. | 39488293 (support); 36283092 (neutral); 28613502 (neutral) | None | 1 |
| The potential positive correlation between chemical ozone and adiponectin expression could arise due to oxidative stress induced by ozone, which may upregulate adiponectin production as part of an anti-inflammatory response. | 38707398 (neutral); 36518405 (neutral); 39106421 (neutral) | None | 0 |

**negative_correlate — selected by KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| ozone negatively correlates with adiponectin. | 34684387 (neutral); 39488293 (support); 36283092 (neutral) | None | 1 |
| The potential negative correlation between chemical ozone exposure and adiponectin levels could arise due to oxidative stress induced by ozone, which may inhibit adiponectin production. | 39488293 (support); 39488293 (neutral); 38631890 (neutral) | None | 1 |

### 28. pancreatic ductal adenocarcinoma / ACSL5

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| stimulate | 0.5000 (selected) | 1.0000 (selected) | 0.8031 (selected) |
| inhibit | 0.5000 | 0.5000 | 0.7763 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**stimulate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| pancreatic ductal adenocarcinoma stimulates ACSL5. | 36949954 (neutral); 42692137 (support); 33924363 (neutral) | None | 1 |
| ACSL5 is upregulated in certain cancers | 39348994 (support); 42692137 (support); 39348994 (support) | None | 1 |
| ACSL5 can promote lipid metabolism | 36816310 (support); 36816310 (neutral); 36816310 (support) | None | 1 |
| Promotion of lipid metabolism by ACSL5 might support tumor growth | 36816310 (neutral); 36816310 (neutral); 42692137 (support) | None | 1 |

### 29. involuntary movements / SERGEF

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| stimulate | 0.5000 (selected) | 0.0000 (selected) | 0.5000 (selected) |
| inhibit | 0.5000 | 0.0000 | 0.5000 |
| no_relation | 0.5000 | 0.0000 | 0.5000 |

**stimulate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| involuntary movements stimulates SERGEF. | 39996989 (neutral); 39996989 (neutral); 40394630 (neutral) | None | 0 |
| The gene SERGEF has been implicated in various cellular processes, including vesicle trafficking. | 35874614 (neutral); 38539466 (neutral); 36393867 (neutral) | None | 0 |
| Given its role, it is possible that SERGEF could influence involuntary movements by modulating neuronal function. | 39996989 (neutral); 39996989 (neutral); 38505140 (neutral) | None | 0 |

### 30. ischemia / CCL17

| Candidate | Text RAG | KnowHD | QBAF–QuEM |
|---|---:|---:|---:|
| stimulate | 0.5000 (selected) | 1.0000 (selected) | 0.6497 (selected) |
| inhibit | 0.5000 | 0.3333 | 0.5276 |
| no_relation | 0.5000 | 0.0000 | 0.2500 |

**stimulate — selected by Text RAG, KnowHD, QBAF–QuEM**

| Claim | Retrieved text PMIDs (QBAF labels) | Retrieved graph records (QBAF labels) | KnowHD support |
|---|---|---|---:|
| ischemia stimulates CCL17. | 39272984 (support); 39293688 (neutral); 39218167 (neutral) | @DISEASE_Ischemia → @GENE_CCL17: stimulate, 1 publication(s) (attack) | 1 |
| CCL17 promotes inflammation | 35321241 (neutral); 41266856 (support); 41266856 (neutral) | None | 1 |
| CCL17 promotes immune cell recruitment | 35321241 (support); 41266856 (neutral); 41266856 (neutral) | None | 1 |
