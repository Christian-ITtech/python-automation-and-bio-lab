from rdkit import Chem
from rdkit.Chem import AllChem

# 1. Charger la molécule depuis le SMILES (en 2D)
smiles_testosterone = "CC12CCC3C(C1CCC2O)CCC4=CC(=O)CCC34C"
mol = Chem.MolFromSmiles(smiles_testosterone)

# 2. Ajouter les atomes d'hydrogène (indispensable en 3D et pour les liaisons H en docking)
mol_3d = Chem.AddHs(mol)

# 3. Générer les coordonnées 3D (méthode ETKDGv3, la plus précise)
AllChem.EmbedMolecule(mol_3d, AllChem.ETKDGv3())

# 4. Minimiser l'énergie (champ de force MMFF94) pour détendre les tensions entre atomes
AllChem.MMFFOptimizeMolecule(mol_3d)

# 5. Sauvegarder le résultat au format .sdf et .pdb
Chem.MolToMolFile(mol_3d, "testosterone_3d.sdf")
Chem.MolToPDBFile(mol_3d, "testosterone_3d.pdb")

print(f"Structure 3D générée avec succès ! Nombre total d'atomes (avec H) : {mol_3d.GetNumAtoms()}")
