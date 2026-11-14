# Figure 解读核心规范 (Figure Interpretation Specification)

本文档是 `paper-os` 中 `Figure解读_<citation_key>.md` 的唯一权威撰写与视觉规范。

---

## 1. Frontmatter 规范 (必填属性)

每个 Figure 解读文件头部必须包含 YAML frontmatter，且**必须包含 `title` 属性（原文完整标题）**：

```yaml
---
title: "Full Original Article Title"
date: YYYY-MM-DD
source:
  - "[[minerUmd_<citation_key>]]"
citation_key: <citation_key>
paper_id: <paper_id>
---
```

- **`title`** (强制必填)：论文的完整英文原始标题（用于 Obsidian Dataview / 知识图谱检索与展示）。
- **`citation_key`**：与文献主条目及目录名完全一致的唯一键（例如 `xuProteasomeguidedHaemSignalling2026`）。
- **`source`**：指向同目录的 MinerU 全文清洗笔记 `[[minerUmd_<citation_key>]]`。
- **`paper_id`**：文献条目的 UUID（若已有主条目，从主条目 frontmatter 继承；若无则生成唯一 UUID）。

---

## 2. 篇首文献元信息 Callout

Frontmatter 之后紧跟一行简洁的学术引用 Callout，格式严格如下：

```markdown
> **FirstAuthor et al., Year, Journal** | DOI: [10.xxxx/xxxx](https://doi.org/10.xxxx/xxxx)
```

---

## 3. Overview 结构（文首必填：精简 Bullet + Mermaid 逻辑图）

在文献元信息之后、第一张 Figure 之前，必须编写 `## Overview`，由**精简要点列表**与**Mermaid 逻辑脉络图**两部分组成，让读者在 30 秒内抓准全文要点与推理主线。

### 3.1 精简 Bullet Points（4–6 条，严控篇幅）

```markdown
## Overview

- **科学问题**：终末耗竭 CD8+ T 细胞如何代偿处理堆积的去极化线粒体，并反向驱动耗竭锁定？
- **模型与方法**：人黑色素瘤 TIL scRNA-seq + 健康人 CD8+ T 细胞体外分化蛋白组/泛素组 + 小鼠肿瘤与 CAR-T 模型。
- **关键发现**：耗竭 T 细胞经 CBLB 介导的蛋白酶体选择性降解线粒体蛋白，大量释放调节性血红素（RH）。
- **核心机制**：RH 经 PGRMC2 入核后结合并灭活 BACH2，解除其对 BLIMP1 的抑制，锁定终末耗竭程序。
- **转化意义**：阻断 PGRMC2 或用硼替佐米预处理人 CD19 CAR-T，可重编程记忆表型并显著提升抗肿瘤疗效。
```

**写作铁律**：
- 严格以 **4–6 条** `- **维度名**：` 单行 bullet 组织（推荐维度：`科学问题`、`模型与方法`、`关键发现`、`核心机制`、`转化意义`，可按临床/方法学论文微调）；
- **极致精简**：每条 **1 句话、≤ 70 字**（不超过 2 行），只保留核心定性/定量结论，次要样本量配比、试剂细节留给正文各 Figure Panel；
- **禁止长段落与嵌套子列表**：严禁在 Overview 内再嵌套 `1. 2. 3.` 子列表或大段背景综述。

### 3.2 Mermaid 逻辑脉络图（`flowchart TD`）

紧随 bullet points 下方，插入一个 ```` ```mermaid ```` 代码块，用结构化流程图展示**全文推进逻辑（按阶段/Figure 脉络）与核心因果/信号轴**（替代冗长文字与单行 `→` 文本）：

````markdown
```mermaid
flowchart TD
    subgraph S1["1. 现象与靶标发现 (Fig. 1–2)"]
        A["终末耗竭 CD8+ T 细胞<br/>(去极化线粒体堆积)"] --> B["CBLB 上调驱动蛋白酶体<br/>选择性降解线粒体蛋白"]
    end

    subgraph S2["2. 机制解析 (Fig. 3–4)"]
        B --> C["线粒体血红素蛋白降解<br/>→ 释放调节性血红素 (RH)"]
        C --> D["PGRMC2 介导 RH 核转位"]
        D --> E["RH 结合并灭活 BACH2<br/>→ 解除 BLIMP1 转录抑制"]
        E --> F["锁定终末耗竭程序<br/>(效应功能↓ / 干性↓)"]
    end

    subgraph S3["3. 干预与转化验证 (Fig. 5–6)"]
        G["阻断 PGRMC2 核转位"] -.->|"恢复 BACH2-BLIMP1 轴"| F
        H["硼替佐米预处理<br/>人 CD19 CAR-T"] -->|"表观遗传重编程<br/>(记忆基序↑)"| I["抗白血病疗效显著提升"]
    end

    classDef problem fill:#FEE2E2,stroke:#B91C1C,color:#1E293B
    classDef mech fill:#F8FAFC,stroke:#475569,color:#1E293B
    classDef tx fill:#D1FAE5,stroke:#047857,color:#1E293B

    class A,F problem
    class B,C,D,E mech
    class G,H,I tx
```
````

**Mermaid 编写与 Obsidian 渲染铁律**：
1. **必须使用 `flowchart TD`（纵向从上到下）**：严禁使用 `LR`（横向在 Obsidian 分屏、侧栏及移动端窄屏下会横向溢出截断）。
2. **节点文本双引号包裹**：所有含括号 `()`、加号 `+`、斜杠 `/`、冒号 `:`、百分号 `%` 或中文标点的节点与边标签，**必须用双引号包裹**（如 `A["文本<br/>(注释)"]`、`-.->|"抑制"|`），换行使用 `<br/>`；节点 ID 仅用纯字母数字（如 `A`、`S1`，禁用中文、连字符 `-` 或保留字 `end`）。
3. **控制规模与按文体适配**：控制在 **6–12 个核心节点**、2–3 个 `subgraph`（尽量标注对应的 `Fig.` 编号范围），每个节点 ≤ 20 字：
   - **机制研究**：`现象/筛选 → 分子轴/因果验证 → 干预/转化`
   - **临床/标志物研究**：`临床痛点与队列 → 特征筛选/动态对比 → 预测模型与外部验证 → 临床决策阈值`
   - **方法学/生信工具**：`现有瓶颈 → 算法设计 → 基准评测 → 队列应用`
4. **深浅主题文字对比度保护**：若使用 `classDef` 浅色背景（如 `#FEE2E2`、`#FEF3C7`、`#D1FAE5`、`#F8FAFC`），**必须显式加上 `color:#1E293B`**，防止 Obsidian 暗黑模式下白字配浅底看不清。

---

## 4. Sub-panel 独立切图与解读规范（🚨 核心视觉标准）

### 4.1 图片来源与 Sub-panel 粒度
- **唯一来源**：插图**必须**来自 canonical 主 PDF（`<paper_dir>/<citation_key>.pdf`），通过 `paper-os detect-subpanels` 或 PyMuPDF 脚本以 $\ge 300$ dpi 无损 PNG 渲染到 `<paper_dir>/figures/<sha256>.png`。
- **独立切图**：**每个 sub-panel（如 a, b, c...）必须单独切出独立的 PNG 文件并在该 panel 下嵌入**，禁止将整张大图作为单图粗暴堆砌。
- **定位依据**：
  - Nature / Cell / Science 等主流期刊正文中，每个 panel 标签（如 `a`, `b`, `c`）均有专属粗体/黑体字阶（例如 Nature 系的 `HelveticaNeueLTStd-Blk` 或 `GraphikNaturel-Black`）。通过 PyMuPDF 提取其坐标，精准计算切图 bbox。
  - 若遇极复杂紧密排版无法可靠切分单个 panel，可成对切分（如 `Panels C-D`），或在确保清晰度前提下回退至整图；**绝不得猜裁或张冠李戴**。

### 4.2 排版骨架

对每一张 Figure（主图与补充图均逐图排版）：

```markdown
## Figure X. <图标题>

> **叙事位置**：一句话说明该图在全文中要回答的问题与逻辑承接。

**Panel A — <简明面板标题>**
![[<sha256>.png]]
> 原文图注核心片断（英文，逐字或关键截取）

- **是什么**：简述该图展示的图表类型与指标（如：各亚群 scRNA-seq 基因集评分）。
- **为什么**：实验目的（如：验证 T 细胞耗竭是否伴随蛋白酶体活性改变）。
- **怎么做**：实验方法与技术平台。**明确标明实验模型/样本来源**（如：**模型：健康人 CD8+ T 细胞体外分化亚群** 或 **数据来源：黑色素瘤 TIL scRNA-seq 公共数据集**）。
- **发现**：该图得出的确凿数据结论与生物学/临床推论。

**Panel B — <简明面板标题>**
...
```

---

## 5. 补充图 (Supplemental Figures) 规范

- 补充图**与主图使用相同格式逐图排版**（`## Figure S1...`），逐 panel 嵌入高清 PNG 与四维解读，严禁缩减为死板表格。
- **主文 PDF 无完整 SM 图注时**：部分期刊（如 Science）主 PDF 不含详细 Supplementary 图注。此时：
  - 尽量从正文 Results 与 Methods 中定位该图描述；
  - 在图注引用区注明：*主 PDF 无完整 SM 图注；此 Legend 据正文引用与 Methods 归纳，非出版社逐字图注*；
  - 严禁空缺或伪造图注。

---

## 6. 自检清单

- [ ] Frontmatter 包含 `title` 属性且为原论文完整标题
- [ ] 顶部包含 `FirstAuthor et al.` 引用与 DOI 链接
- [ ] `## Overview` 包含 4–6 条精简单行加粗维度 bullet（每条 ≤ 70 字，无嵌套子列表或长段落）
- [ ] `## Overview` 包含 `flowchart TD` Mermaid 逻辑脉络图（双引号包裹节点文本、标注 Figure 范围、含深色文字对比度保护）
- [ ] 每个 sub-panel 均有独立的 `![[<sha256>.png]]` 300dpi 嵌入
- [ ] 四维分析（是什么/为什么/怎么做/发现）完整，且「怎么做」中明确标明了动物/细胞模型或数据来源
- [ ] 全文体量通常 $\ge 10$ KB，无空占位符
