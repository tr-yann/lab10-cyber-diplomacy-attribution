[🇬🇧 Read in English](technical-attribution-report_en.md) | 🇫🇷 Version Française

# Rapport d'Attribution Technique : Opération Blackout

**Classification :** SECRET DÉFENSE // RÉSERVÉ AUX DIPLOMATES
**Date :** 15 octobre 2027
**Objet :** Attribution de l'attaque par rançongiciel contre NordEnergie

## 1. Résumé Exécutif
Sur la base d'une convergence de preuves techniques, nous évaluons avec une **Confiance Élevée** (Code de l'Amirauté : B2) que l'attaque par rançongiciel contre NordEnergie a été menée par le "Groupe APT 44" (Advanced Persistent Threat Group 44), qui opère comme un proxy pour les services de renseignement du Pays X.

## 2. Preuves Techniques

### Pilier 1 : Infrastructure
- **Constat :** Les serveurs de Commande et Contrôle (C2) utilisés pour déployer le rançongiciel étaient hébergés chez un fournisseur "bulletproof" spécifique connu pour être une façade pour le renseignement militaire du Pays X.
- **Confiance :** Élevée. (Source A : Agence Nationale de Renseignement ; Information 2 : Probablement vraie).

### Pilier 2 : Code Malveillant
- **Constat :** Le binaire du rançongiciel (SHA-256 : `e3b0c442...`) partage 94 % de son code source avec "BlackEnergy 2.0", une famille de malwares exclusivement attribuée à l'APT 44 lors de campagnes précédentes (2023, 2025).
- **Confiance :** Élevée. (Source A : Laboratoire d'Analyse de Malware Interne ; Information 1 : Confirmée par d'autres sources / Fournisseurs tiers comme Mandiant).

### Pilier 3 : TTPs (MITRE ATT&CK)
- **Constat :** Les attaquants ont obtenu un accès initial via une campagne de spearphishing (T1566) ciblant le CEO, suivie d'un vol de credentials (T1003) et d'un mouvement latéral via RDP (T1021.001). Cette séquence exacte correspond au playbook historique de l'APT 44.
- **Confiance :** Moyenne-Élevée. (Source B : Logs du SOC de NordEnergie ; Information 2 : Probablement vraie).

### Pilier 4 : Défaillance OPSEC
- **Constat :** Lors de l'intrusion, un attaquant s'est accidentellement connecté au serveur C2 depuis une adresse IP géolocalisée dans une installation de renseignement militaire connue dans la capitale du Pays X.
- **Confiance :** Élevée. (Source B : Réquisition FAI ; Information 1 : Confirmée).

## 3. Conclusion
Les preuves ne reposent pas sur une seule adresse IP ou une souche de malware générique. Elles reposent sur une convergence d'infrastructure, de code, de TTPs et d'une défaillance OPSEC. Le seuil pour une action diplomatique est atteint.
