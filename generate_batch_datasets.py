import random
import os
import csv

# Ensure directories exist
os.makedirs("datasets/training", exist_ok=True)
os.makedirs("datasets/testing", exist_ok=True)

def mutate_sequence(seq, mutation_rate=0.01):
    bases = ['A', 'T', 'C', 'G']
    seq_list = list(seq)
    for i in range(len(seq_list)):
        if random.random() < mutation_rate:
            seq_list[i] = random.choice(bases)
    return "".join(seq_list)

# Expanded Seed Library
seeds = {
    "Riftia_pachyptila": "ACCTGGTTGATCCTGCCAGTAGTCATATGCTTGTCTCAAAGATTAAGCCATGCATGTCTAAGTATAAGCATTATACAGTGAAACTGCGAATGGCTCATTAAATCAGTTATGGTTCCTTTGATCGCTCCATCTGTTACTTGGATAACCGTGGTAATTCTAGAGCTAATACATGCTAAAAACCCCGACTTCGGGAG",
    "Bathymodiolus_thermophilus": "GGTCAACAAATCATAAAGATATTGGAACTTTATATTTTATTTTTGGAATTTGAGCAGGAATAGTAGGAACTTCTTTAAGTTTATTAATTCGAGCTGAATTAGGTAATCCCGGTTCTTTAATTGGAGATGATCAAATTTATAATACTATTGTTACAGCTCATGCTTTTATTATAATTTTTTTTATAGTTATACCA",
    "Halomonas_titanicae": "AGAGTTTGATCCTGGCTCAGATTGAACGCTGGCGGCAGGCCTAACACATGCAAGTCGAGCGGAAACGATCCTAGCTTGCTAGGAGGCGTCGAGCGGCGGACGGGTGAGTAATGCATAGGAATCTGCCCGGTAGTGGGGGATAACCTGGGGAAACCCAGGCTAATACCGCATACGTCCTACGGGAGAAAGGGG",
    "Vampyroteuthis_infernalis": "AACATTATATTTTATTTTCGGTATTTGAGCGGGTATAGTAGGTACTTCTTTAAGTTTATTAATTCGAGCTGAGTTAGGTAACCCCGGATCTTTAATTGGGGATGATCAAATCTATAATACTATTGTTACAGCTCATGCTTTTATTATAATTTTTTTTATAGTTATACCTATTATAATTGGGGGTTTTGGTAA",
    "Kiwa_hirsuta": "GCTTGTCTCAAAGATTAAGCCATGCATGTCTAAGTATAAGCACTATATAGTGAAACTGCGAATGGCTCATTAAATCAGTTATGGTTCCTTTGATCGCTCCATCTGTTACTTGGATAACCGTGGTAATTCTAGAGCTAATACATGCTAAAAACCCCGACTTCGGGAGGGGTGTATTTATTAGATAAAAAACCA",
    "Bathynomus_giganteus": "GCCTGCCAGTAGTCATATGCTTGTCTCAAAGATTAAGCCATGCATGTCTAAGTATAAGCACTATATAGTGAAACTGCGAATGGCTCATTAAATCAGTTATGGTTCCTTTGATCGCTCCATCTGTTACTTGGATAACCGTGGTAATTCTAGAGCTAATACATGCTAAAAACCCCGACTTCGGGAGGGGTGT",
    "Rimicaris_exoculata": "AATCATAAAGATATTGGAACTTTATATTTTATTTTTGGAATTTGAGCAGGAATAGTAGGAACTTCTTTAAGTTTATTAATTCGAGCTGAATTAGGTAATCCCGGTTCTTTAATTGGAGATGATCAAATTTATAATACTATTGTTACAGCTCATGCTTTTATTATAATTTTTTTTATAGTTATACCAATTATAATT",
    "Alvinella_pompejana": "GATCCTGCCAGTAGTCATATGCTTGTCTCAAAGATTAAGCCATGCATGTCTAAGTATAAGCATTATACAGTGAAACTGCGAATGGCTCATTAAATCAGTTATGGTTCCTTTGATCGCTCCATCTGTTACTTGGATAACCGTGGTAATTCTAGAGCTAATACATGCTAAAAACCCCGACTTCGGGAGGGGTGTAT",
    "Xenophyophore_sp": "CCGTAGGTGAACCTGCGGAAGGATCATTACCGAGTGCGGGTCCTTTGGGCCCAACCTCCCATCCGTGTCTATTGTACCCTGTTGCTTCGGCGGGCCCGCCGCTTGTCGGCCGCCGGGGGGGCGCCTCTCCCCCCGGAGCCGGGCGCACCGGCGCCCGGGGCCTCCCGTGCGCACCCGTGGCGCACCTGTTCT",
    "Psychropotes_longicauda": "TCCGTAGGTGAACCTGCGGAAGGATCATTGTCGAGTACAAGTAAGCCCGGGTTCTCTGGGCCTCAACCTCCAATCCGAAGCTACAACAACTGTTGTCGCAATCGGCTGCCGCTGTTGTTTCCGAAACCGGACGACCTTCCGAACGCCCGAGCCGCCCGGGAACTCTCGTGAGTACCCGATGCGAACCTGTTC",
    "Unknown_Organism_A": "AGCTAGCTAGCTAGCTGATCGATCGTAGCTAGCTAGCTAGCTAGCATCGATCGATCGTACGATCGATCGATCGTACGTAGCATCGATCGATCGATCGTAGCTAGCTAGCTAGCATCGATCGTAGCATCGATCGTAGCTAGCTAGCTAGCTAGCATCGATCGATCGATCGTAGCTAGCTAGCTAGCTAGCTAG",
    "Unknown_Organism_B": "TGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCATGCG"
}

# --- GENERATE TRAINING SETS (CSV) ---
for i in range(1, 11):
    filename = f"datasets/training/Training_Set_{i}.csv"
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['sequence', 'label'])
        
        # Mix of species for this dataset
        # Randomly select 4-8 species to include in this specific training set
        current_species = random.sample(list(seeds.keys()), k=random.randint(4, 9))
        
        for sp in current_species:
            # Generate 50-100 variants per species for training
            for _ in range(random.randint(50, 100)):
                variant = mutate_sequence(seeds[sp], mutation_rate=0.005) # Low mutation for training
                writer.writerow([variant, sp])
    print(f"Generated {filename}")

# --- GENERATE TESTING SETS (FASTA) ---
for i in range(1, 11):
    filename = f"datasets/testing/Voyage_Sample_{i}.fasta"
    with open(filename, 'w') as fastafile:
        # Each testing set simulates a voyage with different composition
        
        # Randomly select species present in this sample
        voyage_species = random.sample(list(seeds.keys()), k=random.randint(3, 12))
        
        count = 1
        for sp in voyage_species:
            # Generate 20-200 reads per species (simulating abundance diffs)
            num_reads = random.randint(20, 200)
            for _ in range(num_reads):
                variant = mutate_sequence(seeds[sp], mutation_rate=0.03) # Higher mutation for wild samples
                fastafile.write(f">{sp}_read_{count}\n{variant}\n")
                count += 1
                
        # Add some random junk/unknowns
        for _ in range(20):
             junk = "".join(random.choice("ATCG") for _ in range(150))
             fastafile.write(f">Unknown_Environmental_Seq_{count}\n{junk}\n")
             count += 1
             
    print(f"Generated {filename}")
