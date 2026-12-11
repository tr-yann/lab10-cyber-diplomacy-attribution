[🇫🇷 Lire en Français](attribution-methodology_fr.md) | 🇬🇧 English Version

# Attribution Methodology

## 1. The Challenge of Cyber Attribution
In the physical world, a missile leaves a serial number. In cyberspace, attackers can easily spoof IP addresses, use compromised infrastructure (botnets), and plant false flags (e.g., leaving Russian text in the malware code while actually operating from elsewhere).

Therefore, attribution cannot rely on a single technical Indicator of Compromise (IOC). It must be based on a convergence of evidence.

## 2. The Admiralty Code (NATO Standard)
To communicate confidence levels to diplomats and military leaders, we use the Admiralty Code, which grades both the **Source** and the **Information**:

### Source Reliability (A to F)
- **A:** Completely reliable
- **B:** Usually reliable
- **C:** Fairly reliable
- **D:** Not usually reliable
- **E:** Unreliable
- **F:** Reliability cannot be judged

### Information Credibility (1 to 6)
- **1:** Confirmed by other sources
- **2:** Probably true
- **3:** Possibly true
- **4:** Doubtful
- **5:** Improbable
- **6:** Truth cannot be judged

## 3. The Four Pillars of Technical Attribution
We build our attribution report using four distinct technical pillars:
1. **Infrastructure:** Analyzing the Command and Control (C2) servers. Are they hosted on bulletproof hosting frequently used by a specific state actor?
2. **Malware Code:** Analyzing the code. Are there unique coding styles, specific encryption methods, or compiler artifacts that match known malware families?
3. **Tactics, Techniques, and Procedures (TTPs):** How did they attack? (MITRE ATT&CK mapping). Does this match the historical playbook of APT 44?
4. **Operational Security (OPSEC) Failures:** Did the attackers make a mistake? (e.g., logging into a personal email from the C2 server).

## 4. The Confidence Threshold
For the Ministry of Foreign Affairs to issue a public attribution and impose sanctions, the technical evidence must reach **High Confidence**. This means the Admiralty Code must be at least **B2** (Usually reliable source, probably true, confirmed by multiple sources).
