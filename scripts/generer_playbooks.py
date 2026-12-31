
import json
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

# Définir les chemins du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Lire le fichier JSON
with open(BASE_DIR / "data/config.json", "r", encoding="utf-8") as fichier:
    donnees = json.load(fichier)

# Charger les modèles Jinja2
env = Environment(
    loader=FileSystemLoader(BASE_DIR / "templates"),
    trim_blocks=True,
    lstrip_blocks=True
)

# Générer le playbook pour un seul paquet
template_unique = env.get_template("paquet_unique.yml.j2")
playbook_unique = template_unique.render(**donnees)

with open(BASE_DIR / "playbooks/installation_paquet.yml", "w", encoding="utf-8") as fichier:
    fichier.write(playbook_unique)

# Générer le playbook pour plusieurs paquets et un service
template_multiple = env.get_template("paquets_services.yml.j2")
playbook_multiple = template_multiple.render(**donnees)

with open(BASE_DIR / "playbooks/installation_services.yml", "w", encoding="utf-8") as fichier:
    fichier.write(playbook_multiple)

print("Les deux playbooks ont été générés avec succès !")
