# A6 Excavation and Support Design — Complete Output

面向数值模拟的参数化方案概述

面向Abaqus数值模拟验证的0～25 m统一开挖支护参数化方案。

适用范围

当前掌子面前方0～25 m统一开挖支护方案

用于数值模拟的参数（A6主成果，可由A7直接读取）
{
  "parameter_basis": {
    "tunnel_diameter_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "tunnel_height_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "sidewall_height_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "overburden_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "unit_weight_kn_m3": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "lateral_pressure_coefficient": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "rock_modulus_gpa": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "poisson_ratio": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "cohesion_mpa": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "friction_angle_deg": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "shotcrete_thickness_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "shotcrete_strength_mpa": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "steel_set_spacing_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "steel_area_cm2": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "steel_yield_mpa": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "bolt_length_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "bolt_diameter_mm": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "bolt_spacing_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "bolt_capacity_kn": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "installation_distance_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "excavation_steps": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "groundwater_head_m": "A6已根据综合地质评估、开挖支护方案和数值模型需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "max_crown_settlement_mm": "A6已按规范控制指标和Abaqus校核需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "max_horizontal_convergence_mm": "A6已按规范控制指标和Abaqus校核需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "max_invert_heave_mm": "A6已按规范控制指标和Abaqus校核需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "min_safety_factor": "A6已按规范控制指标和Abaqus校核需要补全或纠正为物理范围内的代表值，可人工复核修改。",
    "max_plastic_zone_ratio": "A6已按规范控制指标和Abaqus校核需要补全或纠正为物理范围内的代表值，可人工复核修改。"
  },
  "tunnel_geometry": {
    "tunnel_diameter_m": 10,
    "tunnel_height_m": 8.5,
    "sidewall_height_m": 3.8,
    "advance_length_m": 25
  },
  "rock_mass_parameters": {
    "overburden_m": 100,
    "unit_weight_kn_m3": 24,
    "lateral_pressure_coefficient": 0.65,
    "rock_modulus_gpa": 1.8,
    "poisson_ratio": 0.32,
    "cohesion_mpa": 0.25,
    "friction_angle_deg": 25
  },
  "support_parameters": {
    "shotcrete_thickness_m": 0.22,
    "shotcrete_strength_mpa": 25,
    "steel_set_spacing_m": 0.9,
    "steel_area_cm2": 25,
    "steel_yield_mpa": 345,
    "bolt_length_m": 3.5,
    "bolt_diameter_mm": 25,
    "bolt_spacing_m": 1.2,
    "bolt_capacity_kn": 150,
    "installation_distance_m": 1.5
  },
  "excavation_parameters": {
    "excavation_steps": 3
  },
  "groundwater_and_loads": {
    "groundwater_head_m": 20
  },
  "acceptance_criteria": {
    "max_crown_settlement_mm": 30,
    "max_horizontal_convergence_mm": 40,
    "max_invert_heave_mm": 25,
    "min_safety_factor": 1.5,
    "max_plastic_zone_ratio": 0.8
  },
  "agent_owner": "A6 开挖支护设计Agent",
  "handoff_to": "A7 数值模拟验证Agent",
  "editable_by_user": true,
  "completion_rule": "若大模型输出缺失必要数值，A6后处理会补全为0～25 m统一方案的代表参数，供A7直接建模；用户可在页面JSON框中修改。"
}
参数—开挖/支护方案对应关系
开挖断面参数 tunnel_diameter_m=10.0 m、tunnel_height_m=8.5 m用于确定Abaqus开挖边界和掌子面形状。
围岩参数 rock_modulus_gpa=1.8 GPa、cohesion_mpa=0.25 MPa、friction_angle_deg=25.0°用于控制围岩等效强度与变形。
喷混参数 shotcrete_thickness_m=0.22 m、shotcrete_strength_mpa=25.0 MPa对应初期支护等效刚度。
钢架参数 steel_set_spacing_m=0.9 m、steel_area_cm2=25.0 cm²、steel_yield_mpa=345.0 MPa对应钢架支护刚度与承载能力。
锚杆参数 bolt_length_m=3.5 m、bolt_spacing_m=1.2 m、bolt_capacity_kn=150.0 kN对应围岩加固范围和约束强度。
验收指标 max_crown_settlement_mm=30.0 mm、max_horizontal_convergence_mm=40.0 mm、min_safety_factor=1.5用于A7合规性校核。
地质设计输入
{}
开挖方案
{}
支护设计方案
{}
知识库警告

当前LightRAG已处理文档与指定规范目录不一致；缺少索引：GB 50086-2015 岩土锚杆与喷射混凝土支护工程技术规范_LightRAG检索版.txt、GB 6722-2014 爆破安全规程_LightRAG检索版.txt、JTG 3370.1-2018 公路隧道设计规范 第一册 土建工程_LightRAG检索版.txt、Q-CR 9218-2015 铁路隧道监控量测技术规程_LightRAG检索版.txt、TB 10313-2019 铁路工程爆破振动安全技术规程_LightRAG检索版.txt。本次方案仅能依据实际命中的知识库内容生成。

完整方案JSON
