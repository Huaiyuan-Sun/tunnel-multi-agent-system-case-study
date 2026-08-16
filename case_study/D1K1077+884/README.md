# Case study: D1K1077+884, 0–25 m ahead

This directory contains a complete, sanitized output archive from one execution of the tunnel-construction multi-agent system.

## Case inputs

- Tunnel ID: `T01`
- Current chainage: `D1K1077+884`
- Canonical chainage: `DK1081+862.04`
- Prediction range: `0–25 m` ahead of the tunnel face
- Tunnel face geometry: `10.25 m` high × `9.23 m` wide
- TEM: upper–lower and left–right scans, 60 m depth
- GPR: two lines, 25 m depth

## Multi-agent result

Four perception agents ran in parallel and transferred their structured evidence to A5. A5 reported an overall confidence of `0.78`. The strongest near-field evidence was the fractured, water-bearing exposed face; the most consistent forward anomaly occurred at approximately `16.7–25.0 m`, where both GPR lines showed strong, disordered reflections and attenuation.

## A6 → A7 parameter transparency

Both the A6-generated package and the engineer-reviewed package are published. The verified trial changed cohesion from 0.25 to 0.8 MPa, friction angle from 25° to 32°, shotcrete strength from 25 to 35 MPa, and bolt capacity from 150 to 180 kN. These are calibration/trial values and require field or laboratory confirmation before engineering use.

## Abaqus validation

| Indicator | Result | Control | Status |
|---|---:|---:|:---:|
| Crown settlement | 2.913 mm | ≤ 30 mm | Pass |
| Horizontal convergence | 0.8986 mm | ≤ 40 mm | Pass |
| Invert heave | 1.1398 mm | ≤ 25 mm | Pass |
| Shotcrete stress | 22.3515 MPa | ≤ 23.3333 MPa | Pass |
| Bolt force | 108.7057 kN | ≤ 120 kN | Pass |
| Minimum safety factor | 1.5659 | ≥ 1.5 | Pass |

![Abaqus displacement](images/abaqus/total_displacement.png)

![Abaqus compliance](images/abaqus/compliance_summary.png)

## Output inventory

- `agents/`: individual A1–A7 inputs, outputs, and complete explainability records.
- `data/`: structured platform export, database hit, parameters, metrics, and compliance checks.
- `images/perception/`: annotated TEM and GPR results delivered to the multimodal LLM.
- `images/abaqus/`: five publication-ready Abaqus post-processing figures.
- `abaqus_model/`: input deck and complete extracted ODB numerical fields.
