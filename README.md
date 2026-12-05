# skills

个人维护的 Hermes / [skills.sh](https://skills.sh/) Python 技能合集，支持按需单个安装。

## 技能列表

| 技能 | 说明 | 单独安装 |
| --- | --- | --- |
| [chinese-calendar](skills/chinese-calendar/SKILL.md) | 中国农历转换、法定节假日/工作日查询、本地日程与提醒 | `npx skills add klarkxy/skills@chinese-calendar` |
| [weather](skills/weather/SKILL.md) | 基于 Open-Meteo 的天气预报查询（需指定 `--location`） | `npx skills add klarkxy/skills@weather` |

## 安装

推荐只安装需要的单个技能：

```bash
npx skills add klarkxy/skills@chinese-calendar
npx skills add klarkxy/skills@weather
```

也可以一次性安装仓库内的全部技能（不推荐）：

```bash
npx skills add klarkxy/skills
```

## 使用

安装后在 Hermes 中直接使用 `:calendar` 或 `:weather` 命令；具体参数与依赖说明见各技能目录下的 `SKILL.md`。

## 目录结构

```text
.
├── skills/
│   ├── chinese-calendar/   # 农历、节假日与本地日程技能
│   └── weather/            # Open-Meteo 天气预报技能
└── scripts/
    └── validate_skills.py  # 技能 frontmatter、Python 语法与自检校验脚本
```

## 校验

```bash
python3 scripts/validate_skills.py
```

## License

见 [LICENSE](LICENSE)。
