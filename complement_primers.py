#This code gives the complementary DNA and primers for the strand
from enum import Enum
from sys import argv

# 
# 
# 

DNA_COMPLEMENT = {
    "A": "T", 
    "T": "A",
    "C": "G",
    "G": "C"
}

RNA_COMPLEMENT = {
    "A": "U", 
    "U": "A",
    "C": "G",
    "G": "C"
}


class Bases(Enum):
    DNA = 0
    RNA = 1
    INVALID = 2
    UNKNOWN = 3

def check_bases(sequence: str): 
    VALID_DNA = "ACGT"
    VALID_RNA = "ACGU"
    is_dna = True
    is_rna = True

    for base in sequence:
        if base not in VALID_DNA: 
            is_dna = False
        if base not in VALID_RNA:
            is_rna = False
        
    if not is_dna and not is_rna: 
        return Bases.INVALID
    elif is_dna and is_rna:
        return Bases.UNKNOWN
    elif is_dna:
        return Bases.DNA
    elif is_rna:
        return Bases.RNA

argc = len(argv)
sequence = ""
if argc == 1:
    sequence = input("Enter DNA or RNA strand\n")
elif argc == 2:
    sequence = argv[1]
elif argc == 3 and argv[1] == "-f":
    route = argv[2]
    with open(route, "r") as file:
        sequence = file.read()
sequence = sequence.upper().replace(" ","").replace("\n","")

nucleic_acid = check_bases(sequence)
if (nucleic_acid == Bases.UNKNOWN):
    while True:
        answer = input("Is this DNA or RNA?:\n").upper()
        if (answer == "DNA" or answer == "ADN"):
            nucleic_acid = Bases.DNA
            break
        elif (answer == "RNA" or answer == "ARN"):
            nucleic_acid = Bases.RNA
            break
        else:
            print("Invalid input")
if (nucleic_acid == Bases.DNA):
    complement = ""
    for base in sequence:
        complement += DNA_COMPLEMENT[base]
    print(f"Your cDNA is:\n3' {complement} 5'")
    print(f"cDNA has a length of {len(sequence)} bases")
    while True:
        answer = input("Do you want primers? Y/N\n").upper()
        if (answer == "Y" or answer == "YES"):
            fGC = 0
            rGC = 0
            primerF = sequence[:30:]
            primerR = complement[:-31:-1]
            bestprimerF = sequence[:18:]
            bestprimerR = complement[:-19:-1]

            for runningcount,base in enumerate(primerF):
                if base == "G" or base == "C":
                    fGC += 1
                    if 40 <= fGC/(runningcount+1)*100 and fGC/(runningcount+1)*100 <= 60 and runningcount >= 17:
                        bestprimerF = sequence[:runningcount+1:]
                        break

            fGC = bestprimerF.count("C")
            fGC += bestprimerF.count("G")

            for runningcount,base in enumerate(primerR):
                if base == "G" or base == "C":
                    rGC += 1
                    if 40 <= rGC/(runningcount+1)*100 and rGC/(runningcount+1)*100 <= 60 and runningcount >= 17:
                        bestprimerR = complement[:-runningcount-2:-1]
                        break

            rGC = bestprimerR.count("C")
            rGC += bestprimerR.count("G")
  
            bestfGC = fGC/len(bestprimerF)*100
            bestrGC = rGC/len(bestprimerR)*100
            
            print(f"Your forward primer is:\n5' {bestprimerF} 3'\nIt has a GC content of {bestfGC:.2f}% is {len(bestprimerF)} bases long")
            print(f"Your reverse primer is:\n5' {bestprimerR} 3'\nIt has a GC content of {bestrGC:.2f}% is {len(bestprimerR)} bases long")
            break
        elif (answer == "N" or answer == "NO"):
            print("OK!")
            break
        else:
            print("Invalid input")
elif (nucleic_acid == Bases.RNA):
    complement = ""
    for base in sequence:
        complement += RNA_COMPLEMENT[base]
    print(f"Your cRNA is:\n3' {complement} 5'")
    print(f"cRNA has a length of {len(sequence)} bases")
else: 
    print("DNA strand has a typo")
    