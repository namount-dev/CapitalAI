# CapitalAI

Prototype pédagogique d'application d'IA pour la gestion du capital en banque-assurance.

## Fonctionnalités

- Calcul RAROC pour portefeuilles bancaires et assurance
- Calcul EVA (simplifié) pour les lignes d'activité assurance
- Stress tests crédit et assurance (scénarios macro & climatiques)
- Intégration de scores ESG avec ajustement de la rentabilité
- Moteur de recommandations (allocation de capital & actions de pilotage)
- Dashboard Streamlit avec vue exécutive

## Installation

```bash
git clone <repo_url>
cd CapitalAI
python -m venv venv
source venv/bin/activate  # ou venv\Scripts\activate sous Windows
pip install -r requirements.txt