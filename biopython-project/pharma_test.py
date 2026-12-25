from rdkit import Chem
from rdkit.Chem import Descriptors

# Structure chimique (SMILES) de la Testostérone
smiles_testosterone = "CC12CCC3C(C1CCC2O)CCC4=CC(=O)CCC34C"
mol = Chem.MolFromSmiles(smiles_testosterone)

mw = Descriptors.MolWt(mol)           # Poids moléculaire (< 500 Da)
logp = Descriptors.MolLogP(mol)       # Lipophilie (< 5)
hbd = Descriptors.NumHDonors(mol)     # Donneurs de liaisons H (<= 5)
hba = Descriptors.NumHAcceptors(mol)  # Accepteurs de liaisons H (<= 10)

print(f"Poids moléculaire : {mw:.2f} g/mol")
print(f"LogP (lipophilie) : {logp:.2f}")
print(f"Donneurs H : {hbd} | Accepteurs H : {hba}")
