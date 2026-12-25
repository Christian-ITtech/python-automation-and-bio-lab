from Bio.Seq import Seq

# Creation of a DNA sequence
dna_sequence = Seq("ATGCGTACGTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGC")

# Print the DNA sequence
print("ADN sequence:", dna_sequence)
print("Length of the sequence:", len(dna_sequence))
print("Complement of the sequence:", dna_sequence.complement())
print("Reverse complement of the sequence:", dna_sequence.reverse_complement())
print("Transcription of the sequence (to RNA):", dna_sequence.transcribe())
print("Translation of the sequence (to protein):", dna_sequence.translate())
print("GC content of the sequence:", (dna_sequence.count("G") + dna_sequence.count("C")) / len(dna_sequence) * 100, "%")
