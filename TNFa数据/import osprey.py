import osprey
osprey.start()

# read in the PDB file
pdb = osprey.prep.loadPDB(open('Pocket_ligand_complex.pdb').read())