# Lab 10: Cyber Diplomacy and Incident Attribution

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
This fictional training scenario concerns a critical infrastructure operator in an EU member state facing a ransomware incident that disrupts the national power grid. The simulated technical investigation raises a hypothesis of state-sponsored involvement. The exercise examines how national authorities and the EU might assess attribution, international law and possible diplomatic responses; it does not assert a real incident or actual state responsibility.

## Key Features
- **Attribution Methodology:** Moving from technical Indicators of Compromise (IOCs) to geopolitical attribution (using the Admiralty Code).
- **International Law Mapping:** Applying the Tallinn Manual 2.0 and the UN Charter to a cyber operation.
- **EU Cyber Diplomacy Toolbox:** Applying the EU's Joint Diplomatic Response framework.
- **Diplomatic Playbook:** A step-by-step guide for the Ministry of Foreign Affairs during a cyber crisis.

## Advanced implementation / Implémentation avancée

- [Attribution evidence provenance and decision gates (EN/FR)](05-governance/attribution-evidence-assurance_en_fr.md)
- Deterministic evidence-record validator and tests: `03-implementation/attribution_assurance.py`, `tests/test_attribution_assurance.py`.

## Repository Structure
- `01-context/`: The geopolitical crisis scenario.
- `02-architecture/`: The attribution methodology.
- `03-implementation/`: The technical attribution report.
- `04-operations/`: The diplomatic response playbook.
- `05-governance/`: Mapping the attack to international law.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 10 : Cyberdiplomatie et Attribution d'Incidents

## Le Problème Métier
Ce scénario pédagogique fictif porte sur un opérateur d’infrastructure critique d’un État membre de l’UE confronté à un incident de rançongiciel qui perturbe le réseau électrique national. L’enquête technique simulée soulève l’hypothèse d’une implication étatique. L’exercice examine comment les autorités nationales et l’UE pourraient évaluer l’attribution, le droit international et d’éventuelles réponses diplomatiques ; il ne décrit aucun incident réel ni aucune responsabilité étatique établie.

## Fonctionnalités Clés
- **Méthodologie d'Attribution :** Passer des Indicateurs de Compromission (IOC) techniques à l'attribution géopolitique (en utilisant le Code de l'Amirauté).
- **Mapping du Droit International :** Application du Manuel de Tallinn 2.0 et de la Charte des Nations Unies à une cyberopération.
- **Boîte à Outils de Cyberdiplomatie de l'UE :** Application du cadre de réponse diplomatique conjointe de l'UE.
- **Playbook Diplomatique :** Un guide étape par étape pour le Ministère des Affaires Étrangères lors d'une crise cyber.

## Structure du Répertoire
- `01-context/` : Le scénario de crise géopolitique.
- `02-architecture/` : La méthodologie d'attribution.
- `03-implementation/` : Le rapport d'attribution technique.
- `04-operations/` : Le playbook de réponse diplomatique.
- `05-governance/` : Mapping de l'attaque au droit international.

</details>

## OSINT collection governance / Gouvernance de la collecte OSINT

- [BBOT authorised OSINT workflow (EN/FR)](https://github.com/tr-yann/lab6-threat-intelligence-pipeline/blob/main/docs/BBOT_AUTHORISED_OSINT_EN_FR.md)

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE_EN_FR.md)


## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [attribution confidence and diplomatic decision framework (EN/FR)](05-governance/attribution-confidence-and-diplomatic-decision-framework_en_fr.md)
