[🇬🇧 Read in English](attribution-methodology_en.md) | 🇫🇷 Version Française

# Méthodologie d'Attribution

## 1. Le Défi de l'Attribution Cyber
Dans le monde physique, un missile laisse un numéro de série. Dans le cyberespace, les attaquants peuvent facilement usurper des adresses IP, utiliser des infrastructures compromises (botnets) et planter de faux drapeaux (ex: laisser du texte russe dans le code malveillant alors qu'ils opèrent en réalité d'ailleurs).

Par conséquent, l'attribution ne peut pas reposer sur un seul Indicateur de Compromission (IOC) technique. Elle doit être basée sur une convergence de preuves.

## 2. Le Code de l'Amirauté (Standard OTAN)
Pour communiquer les niveaux de confiance aux diplomates et aux dirigeants militaires, nous utilisons le Code de l'Amirauté, qui évalue à la fois la **Source** et l'**Information** :

### Fiabilité de la Source (A à F)
- **A :** Entièrement fiable
- **B :** Habituellement fiable
- **C :** Assez fiable
- **D :** Habituellement pas fiable
- **E :** Non fiable
- **F :** Fiabilité impossible à juger

### Crédibilité de l'Information (1 à 6)
- **1 :** Confirmée par d'autres sources
- **2 :** Probablement vraie
- **3 :** Peut-être vraie
- **4 :** Douteuse
- **5 :** Improbable
- **6 :** Véracité impossible à juger

## 3. Les Quatre Piliers de l'Attribution Technique
Nous construisons notre rapport d'attribution en utilisant quatre piliers techniques distincts :
1. **Infrastructure :** Analyse des serveurs de Commande et Contrôle (C2). Sont-ils hébergés sur un hébergement "bulletproof" fréquemment utilisé par un acteur étatique spécifique ?
2. **Code Malveillant :** Analyse du code. Y a-t-il des styles de codage uniques, des méthodes de chiffrement spécifiques ou des artefacts de compilateur qui correspondent à des familles de malwares connues ?
3. **Tactiques, Techniques et Procédures (TTPs) :** Comment ont-ils attaqué ? (Mapping MITRE ATT&CK). Cela correspond-il au playbook historique de l'APT 44 ?
4. **Défaillances Opérationnelles (OPSEC) :** Les attaquants ont-ils fait une erreur ? (ex: connexion à un email personnel depuis le serveur C2).

## 4. Le Seuil de Confiance
Pour que le Ministère des Affaires Étrangères puisse émettre une attribution publique et imposer des sanctions, les preuves techniques doivent atteindre une **Confiance Élevée**. Cela signifie que le Code de l'Amirauté doit être au moins **B2** (Source habituellement fiable, probablement vraie, confirmée par de multiples sources).
