# Scenario Package Template

Create scenario packages using the current `05-scenarios/scenario-authoring-standard.md` structure, not the legacy five-file scaffold.

Minimum package:

```text
SXX-descriptive-slug/
├── README.md
├── scenario.yaml
├── 00-scenario-overview.md
├── architecture/README.md
├── student/
│   ├── README.md
│   └── release-manifest.yaml
├── cadre/
│   ├── README.md
│   ├── attack-paths/README.md
│   ├── injects/README.md
│   ├── supporting-elements/README.md
│   └── interventions/README.md
├── range-contract/
│   ├── README.md
│   └── range-contract.yaml
├── assessment/README.md
└── assets/
    ├── cadre/
    └── student/
```

Student scenario artifacts use `export: generated` and must be allowlisted in the scenario release manifest. Never add scenario student content to the generic student export.
