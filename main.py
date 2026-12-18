import json
from pathlib import Path
from datetime import datetime
from system_info import collect_system_info
from storage_info import collect_storage_info
from network_info import collect_network_info
from display import display_report

def main():
    contenu = collect_system_info()
    storage = collect_storage_info()
    network = collect_network_info()
    display_report(contenu, storage, network)
    sauvegarde_donnes(contenu, storage, network)

def sauvegarde_donnes(contenu,storage, network):

    base_dir = Path("reports")

    horodatage = datetime.now().strftime("%Y-%m-%d_%H-%M-%S-%f")

    dossier_projet = base_dir
    dossier_projet.mkdir(parents = True, exist_ok = True)

    fichier = dossier_projet / f"data_{horodatage}.json"
    rapport = {
        "system" : contenu,
        "storage" : storage,
        "network" : network
    }
    rapport_complet =  json.dumps(rapport, indent=4, ensure_ascii= False)

    fichier.write_text(rapport_complet, encoding = "utf-8")
    print(f"[+] Fichier sauvegardé: {fichier}")

if __name__ == "__main__":
    main()