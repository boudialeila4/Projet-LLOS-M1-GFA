def calculer_taux_gc(sequence):
    """Calcule le pourcentage de bases G et C dans une séquence d'ADN."""
    sequence = sequence.upper()
    if len(sequence) == 0:
        return 0.0
    nb_gc = sequence.count('G') + sequence.count('C')
    return (nb_gc / len(sequence)) * 100

def lire_fasta(fichier):
    """Lit un fichier FASTA et retourne un dictionnaire {nom_sequence: sequence}."""
    sequences = {}
    nom_actuel = None
    seq_actuelle = []

    with open(fichier, 'r', encoding='utf-8') as f:
        for ligne in f:
            ligne = ligne.strip()
            if not ligne:
                continue
            if ligne.startswith('>'):
                if nom_actuel:
                    sequences[nom_actuel] = ''.join(seq_actuelle)
                nom_actuel = ligne[1:]  # Enlève le '>'
                seq_actuelle = []
            else:
                seq_actuelle.append(ligne)
        
        if nom_actuel:
            sequences[nom_actuel] = ''.join(seq_actuelle)
            
    return sequences

# Programme principal
if __name__ == "__main__":
    fichier_fasta = "sequences.fasta"
    sequences = lire_fasta(fichier_fasta)

    for nom, seq in sequences.items():
        taux = calculer_taux_gc(seq)
        print(f"{nom} : {taux:.2f}% de GC")
