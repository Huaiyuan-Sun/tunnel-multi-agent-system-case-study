# Tunnel Construction Multi-Agent System — Open Case-Study Outputs

[中文说明](#中文说明) | [Case data](case_study/D1K1077+884/README.md)

This repository releases the complete, sanitized outputs of a drill-and-blast tunnel construction multi-agent case study. It documents the information flow from multi-source geological perception to integrated assessment, LightRAG-assisted excavation/support design, and Abaqus numerical verification.

> This is a research output-data release, not an automatic construction approval. Engineering use requires qualified review, field monitoring, and parameter calibration.

## Architecture

```mermaid
flowchart LR
  A1[A1 Survey report retrieval] --> A5[A5 Integrated geological analysis]
  A2[A2 TEM semantic translation] --> A5
  A3[A3 GPR semantic translation] --> A5
  A4[A4 Tunnel-face recognition] --> A5
  A5 --> A6[A6 LightRAG-assisted excavation and support design]
  A6 --> A7[A7 Abaqus numerical simulation validation]
```

The four perception agents execute independently and in parallel. Their semantic evidence is spatially aligned within an adjustable forward range; this released case uses `0–25 m`.

## Released case

- Chainage: `D1K1077+884` (`DK1081+862.04` after chainage conversion)
- Four marked geophysical images: two TEM views and two GPR lines
- Seven agent records and complete user-visible explainability trace
- A6 original and engineer-reviewed numerical parameter packages
- Abaqus input deck, complete extracted ODB fields, five post-processing figures, and nine compliance checks
- Final validation: all configured criteria passed; minimum support safety factor `1.5659`

![Workflow canvas](case_study/D1K1077+884/images/platform/platform_workflow_view.png)

## Repository structure

```text
case_study/D1K1077+884/
├── agents/          # A1–A7 human-readable and JSON outputs
├── data/            # parameters, results, checks, full sanitized export
├── images/
│   ├── perception/  # annotated TEM and GPR images
│   ├── abaqus/      # numerical post-processing figures
│   └── platform/    # platform screenshots
└── abaqus_model/    # .inp and complete ODB-extracted fields
```

## Reproducibility and exclusions

The original confidential survey report, tunnel-face photographs, geological sketches, copyrighted standards, API credentials, MySQL data directory, LightRAG internal store, Abaqus binary ODB, solver-license files, and local machine paths are not distributed. The repository includes all publishable semantic outputs, parameter handoffs, numerical fields, and figures needed to audit the reported case.

The current Abaqus implementation is a 2D plane-strain model. The reported plastic-zone indicator is a posterior Mohr–Coulomb strength-index estimate based on the elastic stress field; it should not be interpreted as a full 3D nonlinear construction-stage prediction.

## 中文说明

本仓库公开一个钻爆法隧道多智能体协同系统的完整脱敏案例输出。四个感知 Agent 并行生成勘察先验、TEM、GPR 和掌子面语义，A5 完成空间对齐、一致性与冲突分析，A6 结合 LightRAG 生成统一的开挖支护参数包，A7 调用 Abaqus 进行数值验证和合规性校核。

仓库公开了所有可公开的 Agent 文字/JSON、标注图、A6→A7 参数、Abaqus 输入文件、ODB 提取数值场和后处理图。原始涉密工程资料、规范全文、API Key、许可证及本机路径均已排除或脱敏。

## Citation

Please cite this repository using [`CITATION.cff`](CITATION.cff).
