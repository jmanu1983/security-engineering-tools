# Outils d'ingénierie sécurité

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-5.1+-5391FE?logo=powershell&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

Collection de scripts utilitaires pour l'**ingénierie de systèmes de sécurité physique**, principalement autour de l'écosystème Nedap AEOS.

## Outils

### 1. Convertisseur Wiegand (`wiegand-converter/`)

Utilitaires de conversion de numéros de badges pour les systèmes de contrôle d'accès Wiegand. Inclut le hachage SHA-256 et la transformation linéaire pour le mapping de numéros de cartes entre systèmes.

```bash
python wiegand-converter/wiegand_converter.py
```

### 2. Intégration Bernex Padel (`bernex-padel/`)

Pont d'intégration entre le système de réservation de terrains de padel MatchPoint et Nedap AEOS. Récupère les réservations et crée des entrées visiteurs via SOAP.

```bash
# Configurer les variables d'environnement (voir .env.example)
python bernex-padel/padel_integration.py
```

### 3. Générateur de fichier d'import AEOS (`aeos-import-file-generator/`)

Génère des fichiers CSV d'import en masse compatibles AEOS à partir de listes d'accréditation. Gère l'attribution de numéros de badges, le parsing de dates, et le format complet d'import AEOS (60+ colonnes).

```bash
python aeos-import-file-generator/generate_import.py --input liste.csv --output import.csv
```

### 4. Import visiteurs AEOS (`aeos-visitor-import/`)

Traite des listes de visiteurs et produit des fichiers d'import AEOS en utilisant la fonction 9 (upsert personne) avec le type porteur 5 (visiteur). Utilise pandas pour la transformation de données.

```bash
python aeos-visitor-import/process_import.py --input visiteurs.csv
```

### 5. Audit SSH distant (`ssh-remote-audit/`)

Script PowerShell qui audite les équipements AEPU (AEOS Processing Unit) via SSH pour vérifier la configuration JMX Remote sur un parc de contrôleurs.

```powershell
.\ssh-remote-audit\ssh_audit.ps1 -SshUser root
```

## Installation

```bash
git clone https://github.com/jmanu1983/security-engineering-tools.git
cd security-engineering-tools

# Dépendances Python
pip install -r requirements.txt

# Copier et configurer les variables d'environnement
cp .env.example .env
```

## Structure du projet

```
security-engineering-tools/
├── wiegand-converter/
│   └── wiegand_converter.py        # Convertisseur de numéros de badges
├── bernex-padel/
│   └── padel_integration.py        # Pont Padel → AEOS
├── aeos-import-file-generator/
│   └── generate_import.py          # Générateur CSV d'import AEOS
├── aeos-visitor-import/
│   └── process_import.py           # Processeur d'import visiteurs
├── ssh-remote-audit/
│   └── ssh_audit.ps1               # Auditeur SSH AEPU
├── .env.example                    # Modèle de variables d'environnement
├── requirements.txt                # Dépendances Python
└── README.md
```

## Licence

Ce projet est sous licence MIT.
