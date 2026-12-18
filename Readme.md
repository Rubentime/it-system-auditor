# IT System Auditor

## Présentation

IT System Auditor est un outil développé en Python permettant de collecter et d'afficher des informations sur la configuration d'un système informatique.

L'objectif est de disposer rapidement d'une vue d'ensemble de la machine auditée, notamment sur ses caractéristiques système, son espace de stockage et sa configuration réseau.

Le projet s'inscrit dans une démarche d'apprentissage de l'administration systèmes et réseaux, de l'automatisation et de l'audit technique.

## Fonctionnalités

### Informations système

- Nom de la machine
- Système d'exploitation et version
- Architecture
- Version de Python
- Nombre de processeurs logiques

### Informations de stockage

- Lecteur analysé
- Capacité totale
- Espace utilisé
- Espace disponible
- Pourcentage d'utilisation

### Informations réseau

- Interfaces réseau détectées
- État des interfaces (UP/DOWN)
- Vitesse et MTU
- Adresse IPv4
- Masque de sous-réseau
- Adresse MAC
- Passerelle par défaut du système

### Génération de rapports

Les informations collectées sont affichées dans le terminal et enregistrées automatiquement au format JSON dans le dossier `reports/`.

## Technologies utilisées

- Python
- psutil
- JSON
- pathlib
- subprocess
- PowerShell

## Installation

Cloner le projet :

```bash
git clone <URL_DU_DEPOT>
cd it-system-auditor
```

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement sous Windows :

```powershell
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## Utilisation

Lancer l'outil depuis le répertoire du projet :

```bash
python main.py
```

Les informations système, stockage et réseau sont alors collectées et affichées dans le terminal.

Un rapport JSON horodaté est automatiquement créé dans le dossier `reports/`.

## Structure du projet

```text
it-system-auditor/
│
├── main.py
├── system_info.py
├── storage_info.py
├── network_info.py
├── display.py
├── requirements.txt
├── .gitignore
│
└── reports/
```

## Limites actuelles

- Le projet a été développé et testé sous Windows 11.
- Les commandes de récupération de la passerelle sont prévues pour Windows, Linux et macOS, mais les environnements Linux et macOS restent à tester.
- Les informations collectées dépendent des interfaces et ressources accessibles sur la machine auditée.

## Évolutions envisagées

- Amélioration de la détection des passerelles par interface.
- Ajout d'une analyse de l'utilisation des ressources système.
- Détection et signalement de configurations inhabituelles.
- Enrichissement des rapports d'audit.

## Auteur

Projet personnel réalisé dans le cadre de mon apprentissage en systèmes, réseaux et cybersécurité.
