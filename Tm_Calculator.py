import math
ENTHALPY_VALUES_DNA = {
    "AA":-9.1,
    "AT":-8.6,
    "TA":-6.0,
    "CA":-5.8,
    "GT":-6.5,
    "CT":-7.8,
    "GA":-5.6,
    "CG":-11.9,
    "GC":-11.1,
    "GG":-11.0,
    "TG":-5.8,
    "AG":-7.8,
    "TC":-5.6,
    "CC":-11.0,
    "TT":-9.1,
    "AC":-6.5,
}
ENTROPY_VALUES_DNA = {
    "AA":-24.0,
    "AT":-23.9,
    "TA":-16.9,
    "CA":-12.9,
    "GT":-17.3,
    "CT":-20.8,
    "GA":-13.5,
    "CG":-27.8,
    "GC":-26.7,
    "GG":-26.6,
    "TG":-12.9,
    "AG":-20.8,
    "TC":-13.5,
    "CC":-26.6,
    "TT":-24.0,
    "AC":-17.3,
}
ENTHALPY_VALUES_RNA = {
    "AA":-6.6,
    "AT":-5.7,
    "TA":-8.1,
    "CA":-10.5,
    "GT":-10.2,
    "CT":-7.6,
    "GA":-13.3,
    "CG":-8.0,
    "GC":-14.2,
    "GG":-12.2,
    "TG":-10.5,
    "AG":-7.6,
    "TC":-13.3,
    "CC":-12.2,
    "TT":-6.6,
    "AC":-10.2,
}
ENTROPY_VALUES_RNA = {
    "AA":-18.4,
    "AT":-15.5,
    "TA":-22.6,
    "CA":-27.8,
    "GT":-26.2,
    "CT":-19.2,
    "GA":-35.5,
    "CG":-19.4,
    "GC":-34.9,
    "GG":-29.7,
    "TG":-27.8,
    "AG":-19.2,
    "TC":-35.5,
    "CC":-29.7,
    "TT":-18.4,
    "AC":-26.2,
}

entropy = 0
enthalpy = 0 
na_concentration = 0.05
oligo_concentration = 0.0000005
oligo_concentration = oligo_concentration/4
bases = ""
sequence = input("please input sequence:\n")

for i in range(len(sequence)-1):
    bases = sequence[i:i+2]
    enthalpy += ENTHALPY_VALUES_DNA[bases]
    entropy += ENTROPY_VALUES_DNA[bases]
    
tmf = ((enthalpy)/(-0.0108 + (entropy/1000) + (0.001987 * math.log((oligo_concentration)))))+-273.15 + (16.6 * math.log10(na_concentration))
print(f"Theoretical Tm is: {tmf:.2f}°C")