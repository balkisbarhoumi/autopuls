# AutoPuls

[![CI](https://github.com/balkisbarhoumi/autopuls/actions/workflows/ci.yml/badge.svg)](https://github.com/balkisbarhoumi/autopuls/actions/workflows/ci.yml)

AutoPuls surveille une flotte de voitures en direct et signale les pannes **avant** qu'elles arrivent. Une voiture encore « verte » passe en violet dès que l'IA voit sa température monter anormalement.

Projet personnel d'architecture événementielle, réalisé avec Kafka, Spring Boot, Angular et Python.

![L'écran d'AutoPuls avec une panne probable](docs/ecran.png)

## Comment ça marche

```mermaid
flowchart LR
    S[Simulateur Python] -->|mesures| K{{Kafka}}
    K -->|mesures| B[Spring Boot]
    K -->|mesures| IA[IA Python]
    IA -->|risques| K
    K -->|risques| B
    B --> DB[(PostgreSQL)]
    B -->|API REST| A[Angular]
```

1. Le simulateur envoie chaque seconde la température de 5 voitures. L'une d'elles a un moteur qui chauffe petit à petit.
2. L'IA garde les 10 dernières mesures de chaque voiture et calcule un risque de panne.
3. Spring Boot range les mesures, choisit la couleur et transmet le risque.
4. L'écran Angular se met à jour toutes les 2 secondes.

| Couleur | Signification |
|---|---|
| Vert | Tout va bien |
| Violet | Panne probable : température normale, mais risque de 70 % ou plus |
| Orange | À surveiller, à partir de 100 °C |
| Rouge | Danger, à partir de 110 °C |

## Technologies

| Partie | Outils |
|---|---|
| Messages | Apache Kafka 4.1 |
| Backend | Java 21, Spring Boot, Spring Kafka, Spring Data JPA |
| Base de données | PostgreSQL 16 |
| IA | Python, scikit-learn (Random Forest) |
| Frontend | Angular 22, TypeScript |
| Outils | Docker Compose, GitHub Actions, Git |

## Résultats de l'IA

Le modèle est entraîné sur 3000 exemples et évalué sur 1000 autres, qu'il n'a jamais vus :

- 441 voitures malades détectées sur 500
- 39 fausses alertes sur 500 voitures saines

**Limite :** ces données sont simulées. Sur de vrais véhicules, il faudrait plus de capteurs, un historique réel de pannes et une nouvelle évaluation.

## Choix techniques

- **Kafka entre les services.** Si le backend s'arrête, les mesures attendent et sont traitées à son retour.
- **Deux groupes de consommateurs.** Le backend et l'IA reçoivent chacun toutes les mesures, sans se gêner.
- **Le numéro de la voiture sert de clé.** Les mesures d'une même voiture restent dans l'ordre.
- **L'IA regarde la montée, pas seulement la température.** Deux voitures à 94 °C peuvent avoir des risques opposés.

## Lancer le projet

Il faut Docker, Java 21, Node.js et Python 3.

```powershell
git clone https://github.com/balkisbarhoumi/autopuls.git
cd autopuls
py -m pip install -r ia/requirements.txt
py ia/entrainer.py
cd frontend
npm install
cd ..
powershell -ExecutionPolicy Bypass -File .\demarrer.ps1
```

L'écran s'ouvre sur http://localhost:4200. Le script `demarrer.ps1` est prévu pour Windows.

## Prochaines étapes

- WebSocket, pour que le serveur prévienne l'écran dès qu'une mesure arrive

## Autrice

**Balkis Barhoumi**, étudiante en génie logiciel à ESPRIT

[LinkedIn](https://linkedin.com/in/balkis-barhoumi-147a39225)
