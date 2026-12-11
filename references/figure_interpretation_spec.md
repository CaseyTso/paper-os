# Figure 解读核心规范 (Figure Interpretation Specification)

本文档是 `paper-os` 中 `Figure解读_<citation_key>.md` 的唯一权威撰写与视觉规范。

---

## 1. 撰写前 Gateway 门禁 (Pre-writing Gateway Checkpoint)

在开始切图与撰写解读之前，**必须首先对文献类型进行严格判定**：
- **判定依据**：检查文章标题、期刊专栏（如 Review, Review Article, Perspective, Trends, Systemic Review vs Article, Research Article, Letter, Brief Communication）以及 Abstract / 正文结构。
- **模板路由**：
  - **论著型 (Article / Research Article)**：执行【论著模板】（实验四维，Overview 聚焦问题-模型-发现-机制-转化）。
  - **综述型 (Review / Perspective)**：执行【综述模板】（综述四维，Overview 聚焦议题-本体-任务推进-争议-转化版图；文末附核心论著锚点）。

---

## 2. Frontmatter 规范 (必填属性)

每个 Figure 解读文件头部必须包含 YAML frontmatter，且**必须包含 `title` 属性（原文完整标题）**：

```yaml
---
title: "Full Original Article Title"
type: article # 若为综述文献，必须显式标记为 type: review
date: YYYY-MM-DD
source:
  - "[[minerUmd_<citation_key>]]"
citation_key: <citation_key>
paper_id: <paper_id>
---
```

- **`title`** (强制必填)：论文的完整英文原始标题。
- **`type`**：区分文献体裁（`article` 或 `review`），便于 Dataview 知识管理。
- **`citation_key`**：与文献主条目及目录名完全一致的唯一键。
- **`source`**：指向同目录的 MinerU 全文清洗笔记 `[[minerUmd_<citation_key>]]`。

---

## 3. 篇首文献元信息 Callout

Frontmatter 之后紧跟一行简洁的学术引用 Callout，格式严格如下：

```markdown
> **FirstAuthor et al., Year, Journal** | DOI: [10.xxxx/xxxx](https://doi.org/10.xxxx/xxxx)
```

---

## 4. Overview 结构（文首必填：精简 Bullet + Mermaid 逻辑图）

在文献元信息之后、第一张 Figure 之前，必须编写 `## Overview`，由**精简要点列表**与**Mermaid 逻辑脉络图**两部分组成。

### 4.1 精简 Bullet Points（4–6 条，严控篇幅）

- **论著型 5 维度**：
  - **科学问题**：终末耗竭 CD8+ T 细胞如何代偿处理堆积的去极化线粒体？
  - **模型与方法**：人黑色素瘤 TIL scRNA-seq + 小鼠肿瘤与 CAR-T 模型。
  - **关键发现**：CBLB 介导蛋白酶体降解线粒体蛋白，释放调节性血红素 (RH)。
  - **核心机制**：RH 经 PGRMC2 入核结合并灭活 BACH2，解除对 BLIMP1 的抑制。
  - **转化意义**：阻断 PGRMC2 可重编程记忆表型并显著提升抗肿瘤疗效。

- **综述型 5 维度**：
  - **领域背景与核心议题**：单细胞测序仅具破坏性快照特征，亟需从关联统计转向可外推的因果机制模型。
  - **范式演进与建模本体**：提出五大底层建模概念（表征学习、解耦、因果推断、机制发现、群体追踪），将百余种工具收敛至统一本体。
  - **任务推进逻辑**：建立「理解 (Understand) → 外推 (Extrapolate) → 指导 (Guide)」三层递进范式，贯通机制解析与实验闭环。
  - **领域争议与关键警示**：网络先验收益多来自隐式稀疏正则化而非真实拓扑；线性基线常打平复杂深度模型。
  - **转化版图与落地瓶颈**：需以严格分布外 (OOD) 泛化评测与「模型预测-高通量湿实验」主动学习闭环替代简单交叉验证。

**写作铁律**：
- 严格以 **4–6 条** `- **维度名**：` 单行 bullet 组织；
- 每条 **1 句话、≤ 70 字**；
- 严禁长段落或嵌套子列表。

### 4.2 Mermaid 逻辑脉络图（`flowchart TD`）

- 必须使用 `flowchart TD`（纵向排版，禁止 `LR`）。
- 节点文本必须双引号包裹，换行使用 `<br/>`。
- 浅色 `classDef` 背景必须附带 `color:#1E293B`，确保暗黑模式可读。

---

## 5. Figure 解读正文骨架（双模式）

### 模式 A：论著型（实验四维）

```markdown
## Figure 1. <图标题>
> **叙事位置**：一句话说明该图在全文中要回答的核心科学问题。

**Panel A — <简明面板标题>**
![[<sha256>.png]]
> 原文图注核心片断（英文，逐字或关键截取）

- **是什么**：简述该图展示的图表类型与指标。
- **为什么**：实验目的。
- **怎么做**：实验设计，**必须明确标明实验模型/样本来源**。
- **发现**：客观数据结论与推论。
```

### 模式 B：综述型（综述四维 + 文末锚点矩阵）

```markdown
## Figure 1. <图/示意图标题>
> **叙事位置**：一句话说明该图建立的机制/概念全局图谱。

**Module A / Panel A — <简明模块标题>**
![[<sha256>.png]]
> 原文图注核心片断

- **概念范畴**：该模块展示的生物学/计算层面。
- **核心通路 / 机制流**：信号流向、分子级联或计算处理流程。
- **领域共识 vs 新见解**：指明教材级常识与最新机制修正/争议点。
- **转化锚点与争议 / 选型指南**：临床/计算选型建议、理论边界与注意事项。

---

## 核心论著锚点与理论溯源 (Landmark References)

| 理论突破 / 核心概念 | 代表作与提出者 | 核心贡献与模型 | 在知识库中的意义 |
| :--- | :--- | :--- | :--- |
| **反事实细胞状态预测** | Lotfollahi et al., 2019, *Nat Methods* (`scGen`) | 首次将变分自编码器结合向量代数用于潜空间细胞扰动跨细胞型预测 | 因果推断在单细胞应用的开山之作 |
| **图神经网络跨基因外推** | Roohani et al., 2023, *Nat Biotechnol* (`GEARS`) | 利用 GO 知识图谱结构偏置预测多基因扰动组合的遗传互作 | 解决组合扰动组合爆炸的关键范式 |
```

---

## 6. 自检清单

- [ ] 完成 **撰写前 Gateway 门禁** 检查，确认文献体裁并匹配对应模板
- [ ] Frontmatter 包含 `title` 属性（综述标记 `type: review`）
- [ ] 顶部包含 `FirstAuthor et al.` 引用与 DOI 链接
- [ ] `## Overview` 包含 4–6 条精简单行加粗维度 bullet（每条 ≤ 70 字）
- [ ] `## Overview` 包含 `flowchart TD` Mermaid 逻辑脉络图（暗黑模式文字对比度受保护）
- [ ] 论著型严格落实「实验模型/样本来源」，综述型落实「概念范畴/机制流/新见解/选型建议」
- [ ] 综述型文末包含规范的「核心论著锚点与理论溯源」矩阵表
- [ ] 图像严格为 300dpi Sub-panel / 概念模块单独切分，全篇体量 ≥ 15 KB
