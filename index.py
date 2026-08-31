from Bio.Seq import Seq

#working with actual data
#a FASTA file downloaded from NCBI
with open('dreb1h.fasta', 'r') as file:
    seq= ''
    for line in file:
        if line.startswith(">"): #ignore the line that startes with > which is called header
            continue
        else:
            seq += line.strip('\n')
seq_len = len(seq) #total nucleotide count
nuc_count = {
    'A': seq.count('A'),
    'T': seq.count('T'),
    'G': seq.count('G'),
    'C': seq.count('C')
}
gc_content = (nuc_count['G'] + nuc_count['C']) / seq_len * 100
# print (seq.count('ATG')) #counting the start codon

#checking for codons in reading frame
stop_codons = ['TAA', 'TAG', 'TGA']
start_codon = 'ATG'
orf = []
# checking for codons in reading frame 1
for i in range(0, len(seq) - 2, 3): #in range (start, stop, step)
    #start = 0; step = len(seq)-2; step = 3
    codon = seq[i:i+3]
    if codon == start_codon:
        for j in range(i+3, len(seq) - 2, 3):
            if seq[j:j+3] in stop_codons:
                orf1 = seq[i:j+3]
                orf.append(orf1)
                # print(orf)
                # print('1', i, j, len(orf))
                break

#checking for codons in reading frame 2
for i in range(1, len(seq) - 2, 3): #in range (start, stop, step)
    #start = 1; step = len(seq)-2; step = 3
    codon = seq[i:i+3]
    if codon == start_codon:
        for j in range(i+3, len(seq) - 2, 3):
           if seq[j:j+3] in stop_codons:
               orf2 = seq[i:j+3] 
               orf.append(orf2)
            #    print('2', i, j, len(orf2)) #apparently there are no possible start& stop codon in frame 2

for i in range(2, len(seq) - 2, 3): #in range (start, stop, step)
    #start = 2; step = len(seq)-2; step = 3
    codon = seq[i:i+3]
    if codon == start_codon:
        for j in range(i+3, len(seq) - 2,3):
            if seq[j:j+3] in stop_codons:
                orf3 = seq[i:j+3]
                orf.append(orf3)
                # print('3',i, j, len(orf3))
                break

# print(max(orf, key=len))

#orking with the longest ORF
longest_orf = max(orf, key=len) #len= 795. codon=265
# print(len(longest_orf))
codon_list = []
for i in range(0, len(longest_orf) -2, 3):
    codon = longest_orf[i:i+3]
    codon_list.append(codon)

uniq_codon = set(codon_list) #to know the number of uniq codon in the longest orf
# print(len(uniq_codon)) #44

# template = {
#     'ATG':'M',
#     'TGT':'C',
#     'TTT':'F',
#     'GAG':'E',
#     'TAA':'*',
#     'TTG':'L',
#     'AGC': 'S'...
# }  #initially wanted to create the template manually, if the orf seq wasn't so long

#working with biopython.seq to translate to amino-acid
longest_orf = Seq(longest_orf)
protein_seq = longest_orf.translate() #len = 265
# print(protein_seq)
