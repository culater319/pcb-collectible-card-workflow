# GitHub 发布清单

## 1. 版权与授权

- [ ] 不复制 GPL/AGPL 等强传染协议代码，除非整个项目按兼容协议开源；
- [ ] 不捆绑板厂官方 API 文档、付费素材、字体或图片；
- [ ] 示例使用自制、CC0、MIT 或明确可再分发的素材；
- [ ] 对第三方 IP、角色、logo、字体和水印保留授权提示；
- [ ] 如引用公开规则，保留来源链接和核验日期。

## 2. 技能包完整性

- [ ] `SKILL.md` 的 YAML frontmatter 只包含 `name` 和 `description`；
- [ ] `name` 与目录名一致，使用小写字母、数字和连字符；
- [ ] 描述包含触发场景，便于技能匹配；
- [ ] 所有文档中引用的脚本和文件真实存在；
- [ ] 脚本通过基础运行测试；
- [ ] 示例 JSON 可被 `validate_job.py` 校验；
- [ ] 没有占位 TODO、临时日志或缓存文件。

## 3. 工程质量

- [ ] 明确技能只提供流程和辅助脚本，不保证板厂审核通过；
- [ ] 明确不自动下单、不自动付款；
- [ ] 板厂工艺规则标注“以下单页和工厂 CAM 为准”；
- [ ] 对 EDA 版本差异、API 变更和 Gerber 验收保留适配说明；
- [ ] 提供问题反馈模板：EDA 版本、操作系统、板厂、错误日志、示例 JSON。

## 4. GitHub 仓库建议结构

```text
pcb-collectible-card-workflow/
├── SKILL.md
├── README.md
├── LICENSE
├── .gitignore
├── references/
├── scripts/
└── assets/
```

若希望仓库根目录直接作为技能目录，保持 `SKILL.md` 在根目录。若同时维护多技能 monorepo，可把本目录放入 `skills/pcb-collectible-card-workflow/`，并在根 README 说明安装方式。

## 5. 发布命令参考

```bash
cd pcb-collectible-card-workflow
python3 scripts/validate_job.py assets/job.example.json
python3 scripts/estimate_gold_area.py assets/gold_area.example.json
git init
git add .
git commit -m "Initial open-source PCB card workflow skill"
```
