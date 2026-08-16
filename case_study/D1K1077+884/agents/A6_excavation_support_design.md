# A6 — 开挖支护设计Agent

**Status:** `completed`  
**Role:** 接收综合地质评估和勘察报告先验，通过LightRAG检索规范知识，优先生成Abaqus数值模拟参数包，并给出与参数一致的0～25 m统一开挖支护方案。

## Inputs

- prediction_request_id=05a75fca-8472-432a-a1ec-a3a46ceaa7e2

## Outputs

- 面向Abaqus数值模拟验证的0～25 m统一开挖支护参数化方案。
- 数值模拟参数包：已生成/已补全，可由A7读取并可人工复核修改

## Error

None
