# git-demo-warehouse

财务人的 Git 云仓库 · 课堂演示仓库

| 文件 | 用途 |
|---|---|
| `费用明细.csv` | 月度费用流水（模拟） |
| `汇总.py` | 按部门、科目汇总费用并打印合计 |

## 演示路线

1. v1 初始化：明细、脚本、说明
2. v2 新增简报模板，修正展会差旅费归属
3. v3 误删明细表头，汇总脚本崩溃
4. v4 `git revert` 一键回滚，恢复可用

## 本地运行

```bash
python 汇总.py
```

## 课堂演示页

https://xionfei-hub.github.io/git-demo-warehouse/

【教学模拟数据，不得用于经营与报税决策】