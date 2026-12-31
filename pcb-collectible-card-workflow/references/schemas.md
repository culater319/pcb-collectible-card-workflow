# JSON 契约

以下结构用于任务记录、几何交换和 QA 报告。字段可按平台扩展。

## 1. job.json

```json
{
  "schema_version": "1.0",
  "project": {
    "sanitized_name": "example-anniversary-card",
    "theme": "generic-memory-card",
    "source_rights": "user-provided-or-licensed"
  },
  "craft_route": "monochrome_standard",
  "board": {
    "width_mm": 80,
    "height_mm": 50,
    "sides": "double",
    "thickness_mm": 1.6,
    "outline": "rectangle",
    "corner_radius_mm": 0
  },
  "process": {
    "mask_color": "matte_black",
    "surface_finish": "ENIG",
    "silkscreen_color": "white",
    "gold_budget_percent": 20,
    "gold_area_estimate_mm2": 545.1,
    "board_area_mm2": 4000
  },
  "artwork": {
    "front_master": "front_master.png",
    "back_master": "back_master.png",
    "front_approved": true,
    "back_approved": true,
    "text_elements": [
      {
        "side": "front",
        "text": "EXAMPLE TITLE",
        "font_style": "script",
        "position": "top-center",
        "editable": true
      }
    ]
  },
  "hole": {
    "enabled": true,
    "type": "PTH",
    "x_mm": 35,
    "y_mm": 20,
    "drill_mm": 3.0,
    "pad_diameter_mm": 5.0,
    "edge_distance_mm": 5.0
  },
  "delivery": {
    "visual_preview": true,
    "eda_project_saved": true,
    "gerber_exported": false,
    "order_submitted": false
  }
}
```

## 2. geometry.json

```json
{
  "schema_version": "1.0",
  "units": "mm",
  "origin": "board_center",
  "board": {
    "width": 80,
    "height": 50,
    "outline": []
  },
  "front": {
    "copper": [],
    "gold": [],
    "mask_open": [],
    "silkscreen": []
  },
  "back": {
    "copper": [],
    "gold": [],
    "mask_open": [],
    "silkscreen": []
  },
  "holes": [
    {
      "id": "hole-1",
      "type": "PTH",
      "x": 35,
      "y": 20,
      "drill": 3.0,
      "pad_diameter": 5.0,
      "solder_mask_expansion": 0
    }
  ],
  "meta": {
    "back_orientation": "back_view_converted_to_bottom_coordinates",
    "gold_area_mm2": 545.1,
    "vectorizer": "replace-with-tool-name-and-version",
    "approved_preview": "sanitized-preview.png"
  }
}
```

多边形环建议使用 `[x, y, x, y, ...]` 或平台要求的扁平路径；具体 EDA 适配器负责转换。

## 3. qa-report.json

```json
{
  "schema_version": "1.0",
  "visual": {
    "clarity_pass": true,
    "identity_pass": true,
    "text_exact": true,
    "layout_pass": true,
    "front_approved": true,
    "back_approved": true,
    "issues": []
  },
  "manufacturing": {
    "min_line_width_mm": 0.18,
    "board_edge_clearance_mm": 0.6,
    "gold_percent": 13.6,
    "gold_budget_pass": true,
    "outline_closed": true,
    "holes_verified": true,
    "back_orientation_verified": true,
    "gerber_verified": false
  },
  "eda": {
    "project_saved": true,
    "layer_counts": {
      "1": 12,
      "2": 8,
      "3": 30,
      "4": 18,
      "5": 12,
      "6": 8
    },
    "drc_count": 0,
    "screenshot_reviewed": true
  },
  "remaining_risks": [
    "工厂 CAM 审核仍可能调整线宽、开窗或孔环"
  ]
}
```

## 4. 面积输入 `gold_area.json`

```json
{
  "board_width_mm": 80,
  "board_height_mm": 50,
  "front_gold_area_mm2": 320.0,
  "back_gold_area_mm2": 200.0,
  "holes": [
    {
      "drill_diameter_mm": 3.0,
      "pad_diameter_mm": 5.0,
      "sides": 2
    }
  ],
  "budget_percent": 20
}
```

## 5. 最小校验规则

- 尺寸必须为正数，宽高顺序明确；
- 双面必须有背面工艺数据，除非明确复用正面；
- 孔的环外径必须大于钻孔直径；
- 金区面积必须来自矢量面积、栅格估算或工厂口径，不能凭空填写；
- `gerber_exported`、`order_submitted` 只能在真实执行后设为 `true`。
