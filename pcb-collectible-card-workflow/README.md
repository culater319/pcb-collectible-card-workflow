# PCB Collectible Card Workflow

一套面向 AI Agent 的 PCB 艺术收藏卡工作流技能：从照片/插画素材开始，完成工艺路线确认、高清母稿、视觉减法、典藏卡美化、正反面质检、工艺分层、挂孔与背面朝向处理、EDA 写入自检和发布前检查。

本项目是**流程与提示词技能包**，不是板厂生产保证，也不包含自动下单、付款或未经授权的 EDA 自动化。

## 适合场景

- 把照片、纪念图、角色插画、卡通图做成 PCB 收藏卡/挂件；
- 在“彩色丝印”和“黑金白等单色标准工艺”之间做路线确认；
- 生成可复用的图像简化、线稿、典藏美化和质检提示词；
- 把正反面视觉稿转换为铜、阻焊、丝印、钻孔等制造层；
- 在写入嘉立创 EDA 专业版前后做层计数、孔位、金区面积和朝向自检；
- 把个人工作流整理成可复用、可开源的 Skill。

## 工作流

```text
G0 开场契约：工艺路线 / 尺寸 / 双面 / 阻焊 / 沉金 / 孔位 / 交付终点
  ↓
G1 素材审计：分辨率、授权、高清母稿
  ↓
G2 视觉制作：减法、线稿、典藏边框、精确文字排版
  ↓
G3 用户视觉确认：正反面预览 + 局部放大
  ↓
G4 独立质检：清晰度、文字、闭合线、审美、返工
  ↓
G5 工艺几何：铜 / 阻焊开窗 / 白丝印 / 金区 / 挂孔 / 背面朝向
  ↓
G6 EDA 写入与自检：层计数、焊盘、DRC、截图、Gerber 前复核
```

## 快速开始

### 1. 安装为 Skill

把整个目录复制到客户端的 skills 目录，确保 `SKILL.md` 位于技能目录根部，然后重启或刷新技能列表。

也可以直接把本仓库作为普通资料包，让 AI Agent 阅读 `SKILL.md` 后按流程执行。

### 2. 校验任务契约

```bash
python3 scripts/validate_job.py assets/job.example.json
```

### 3. 估算沉金面积

```bash
python3 scripts/estimate_gold_area.py assets/gold_area.example.json
```

### 4. 检查图片分辨率

```bash
python3 scripts/qa_image.py path/to/master.png --width-mm 80
```

## 目录结构

```text
pcb-collectible-card-workflow/
├── SKILL.md
├── README.md
├── LICENSE
├── references/
│   ├── intake-contract.md
│   ├── visual-prompts.md
│   ├── qa-rubric.md
│   ├── pcb-process-map.md
│   ├── eda-adapter.md
│   ├── schemas.md
│   └── release-checklist.md
├── scripts/
│   ├── validate_job.py
│   ├── estimate_gold_area.py
│   └── qa_image.py
└── assets/
    ├── job.example.json
    ├── gold_area.example.json
    └── qa-report.example.json
```

## 关键原则

1. **先锁工艺路线**：彩色丝印与单色标准工艺不能混用一套压色流程。
2. **先确认视觉稿，再写 EDA**：任何修改都应重出预览并确认。
3. **高清母稿优先**：避免反复量化、矢量化和矢量重渲染导致细节丢失。
4. **精确文字用字体层叠加**：不要依赖图像模型生成花体字、日期和人名。
5. **画布颜色不等于成品颜色**：EDA 分层截图只用于结构自检。
6. **金区按双面合算**：免费沉金阈值和券规则以下单页及板厂 CAM 审核为准。
7. **挂孔是物理孔**：背面图案可镜像，孔位不能随图案错误镜像。

## 工艺说明

黑金白标准工艺的基础映射：

| 效果 | 铜层 | 阻焊层 | 丝印层 |
|---|---|---|---|
| 沉金/金属色 | 有铜 | 开窗 | 不画或按工艺裁剪 |
| 阻焊亮档 | 有铜 | 盖住 | — |
| 阻焊暗档/黑底 | 无铜 | 盖住 | — |
| 白色图案/文字 | 任意 | 盖住 | 白丝印 |

板厂规则、免费打样范围、沉金面积阈值、最小线宽和 Gerber 要求可能变化。下单前请重新核验板厂官方页面和下单页。

## 素材授权

第三方照片、插画、角色、字体、logo、水印和 IP 需自行确认授权。

## License

MIT License，详见 [LICENSE](LICENSE)。
