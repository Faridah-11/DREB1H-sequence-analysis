# In-silico Characterization of a Predicted DREB1H Transcript from Zea mays

## Overview

This project presents an in-silico analysis of a predicted *Zea mays* dehydration-responsive element-binding protein 1H (DREB1H) mRNA sequence.

The project was carried out as a practical exercise in learning Python and bioinformatics, with a focus on understanding how biological sequences can be processed and analyzed computationally.

The sequence was obtained from the National Center for Biotechnology Information (NCBI) and corresponds to accession XM_008672111.3

## Objectives

The main objectives of this project were to:

- Process and analyze a biological sequence using Python.
- Calculate basic nucleotide sequence statistics.
- Examine reading frames and identify candidate open reading frames (ORFs).
- Identify the longest candidate ORF.
- Translate the candidate ORF into an amino-acid sequence.
- Use sequence similarity analysis to investigate the identity of the predicted protein.
- Gain practical experience with Python, Biopython, and biological sequence analysis.

## Data

Organism: *Zea mays*  
Gene: DREB1H  
NCBI Accession: XM_008672111.3  
Sequence type: mRNA  
NCBI description: PREDICTED: *Zea mays* dehydration-responsive element-binding protein 1H (LOC103647602), mRNA

## Analyses Performed

### 1. Sequence Processing

The FASTA sequence was initially processed using Python to remove the FASTA header and obtain the nucleotide sequence for analysis.

Biopython was subsequently introduced to handle biological sequence data more appropriately.

### 2. Sequence Length

The analyzed sequence contained:

**1,252 nucleotides**

### 3. Nucleotide Composition

The nucleotide counts were:

| Nucleotide  |  Count 
| A           |     210 
| T           |     206 
| G           |     378 
| C           |     458 

Cytosine (C) had the highest nucleotide count in the sequence.

### 4. GC Content

The GC content was calculated as:

**66.77%**

GC content was calculated as:

> GC% = (G + C) / total sequence length × 100

### 5. Reading Frame and ORF Analysis

The sequence was examined in different reading frames to identify potential open reading frames.

A candidate ORF identified in **reading frame 3** extended from approximately position **335 to 1127**.

The candidate ORF had a length of:

**795 nucleotides**

Since three nucleotides correspond to one codon:

**795 / 3 = 265 codons**

### 6. DNA-to-Protein Translation

The candidate ORF was translated using Biopython.

The resulting translation contained:

**264 amino acids + terminal stop signal**

The predicted protein sequence was:
MDTAGLVQHATSSSSTSTSASSSSSSSEQQSKAAWPPSPASSPQQPPKKRPAGRTKFRETRHPVFRGVRRRGAAGRWVCEVRVPGRRGARLWLGTYLAAEAAARAHDAAMLALQGRGAGRLNFPDSARLLAVPPPSALPGLDDARRAALEAVAEFQRRSGAADEATSGASPPSSSPSLPDVSAAGSPAAALEHVPVKADEAVALDLDGDVFEPDWFGDMDLELDAYYASLAEGLLVEPPPPAAAWDHEDCCDSGAADVALWSYY*

The terminal `*` represents the stop codon and is not an amino acid.

### 7. Protein Sequence Similarity

The predicted protein was investigated using BLASTp through NCBI.

The sequence showed similarity to DREB/dehydration-responsive element-binding proteins, supporting the annotation associated with the original NCBI sequence.

## Tools and Resources

- **Python** — sequence processing and basic computational analysis
- **Biopython** — biological sequence manipulation and DNA-to-protein translation
- **NCBI** — sequence retrieval and BLASTp analysis
- **VS Code** — development environment

## Key Findings

The analysis demonstrated that:

1. The NCBI sequence contains 1,252 nucleotides.
2. The sequence has a GC content of approximately 66.77%.
3. Multiple reading frames were investigated for candidate ORFs.
4. A 795-nucleotide candidate ORF was identified in reading frame 3.
5. Translation of the candidate ORF produced a predicted 264-amino-acid protein.
6. BLASTp analysis showed similarity to DREB proteins, consistent with the NCBI annotation.

## Limitations

This project represents an introductory in-silico sequence analysis and should not be considered experimental confirmation of DREB1H function.

The original NCBI record is labelled **PREDICTED**, and computational sequence similarity alone does not establish biological function experimentally.

Further analyses, such as protein-domain identification and comparison with related DREB proteins, could provide additional support for the predicted annotation.

## What I Learned

This project provided practical experience with:

- FASTA files
- DNA sequence manipulation
- Python loops and conditional statements
- strings, lists, dictionaries, and sets
- nucleotide counting
- GC-content calculation
- reading frames
- open reading frames
- codons and genetic-code translation
- Biopython `Seq`
- DNA-to-protein translation
- BLASTp
- interpreting biological sequence data

## Future Work

Possible extensions of this project include:

- Identification of conserved protein domains
- Analysis of amino-acid composition
- Calculation of predicted protein properties
- Multiple sequence alignment with related DREB proteins
- Phylogenetic analysis of related DREB proteins
- Further investigation of conserved regions within the DREB/AP2 family


**Project status:** Completed introductory sequence-analysis project

**Author:** Abdulwahab Faridah

**Date:** August, 2026
