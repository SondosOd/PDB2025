
# make a codon table
bases = "tcag".upper()
codons = [a + b + c for a in bases for b in bases for c in bases]
amino_acids = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
codon_table = dict(zip(codons, amino_acids))

   

def find_codons(seq):
    seq = seq.upper().strip()
    codons = []
    # create a range in steps of 3

    for i in range(0, len(seq), 3):
        codon = seq[i:i+3]
        codons.append(codon)
    return codons


def calc_gc_content(seq):
    seq=seq.upper()
    C_count = seq.count('C')
    G_count = seq.count('G')
    gc_content = (C_count + G_count) / len(seq) 
    return gc_content 

print('My name is:')
print(__name__)
if __name__ == '__main__':
    seqFile = 'BCPy/mySequences.txt'
    showAT = False
    cutoff = 30

    count = 0
# read in the file using with 
with open('sequences_lecture4.txt', 'r') as file:
    # iterate through lines of the file 
     for seq in file:
            count += 1
            # calculate GC content and create output string
            gcContent = calc_gc_content(seq)
            output = 'Sequence {}: GC content {}%\n'.format(count, round(gcContent, 2))
            # if requested, calculate AT content and add to output string
            if showAT:
                atContent = 100 - gcContent
                output = output + 'Sequence {}: AT content {}%\n'.format(count, round(atContent, 2))
            # if gcContent is less than the cutoff, report that this is likely Plasmodium
            if gcContent < cutoff:
                output = output + 'Sequence {} is likely Plasmodium\n'.format(count)
            print(output)

        