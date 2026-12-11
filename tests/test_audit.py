"""Tests for paper_os audit module."""

import shutil
import tempfile
import unittest
from pathlib import Path

from paper_os.audit import audit_single_paper, audit_vault_literature


class TestAudit(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.lit_dir = self.tmp / "05 Literature"
        self.paper_dir = self.lit_dir / "testPaper2026"
        self.figures_dir = self.paper_dir / "figures"
        self.figures_dir.mkdir(parents=True)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_audit_missing_files(self):
        res = audit_single_paper(self.paper_dir)
        self.assertFalse(res["passed"])
        self.assertTrue(any("Missing primary literature note" in e for e in res["errors"]))
        self.assertTrue(any("Missing Figure interpretation note" in e for e in res["errors"]))

    def test_audit_short_stub_failure(self):
        # Create minimal primary note
        (self.paper_dir / "testPaper2026.md").write_text("item", encoding="utf-8")

        # Create short stub figure note (< 10 KB)
        stub_text = """---
title: "A Test Paper Title"
citation_key: testPaper2026
paper_id: 123456
---

## Overview
- **研究背景**：测试
- **主要方法**：测试
- **关键结论**：测试
- **研究意义**：测试

## Figure 1. Test
![[0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef.png]]
- **是什么**：测试
- **为什么**：测试
- **怎么做**：测试
- **发现**：测试
"""
        (self.paper_dir / "Figure解读_testPaper2026.md").write_text(stub_text, encoding="utf-8")
        res = audit_single_paper(self.paper_dir)
        self.assertFalse(res["passed"])
        self.assertTrue(any("below the minimum quality floor" in e for e in res["errors"]))

    def test_audit_missing_title_failure(self):
        # Create primary note
        (self.paper_dir / "testPaper2026.md").write_text("item", encoding="utf-8")

        # Create long figure note without title in frontmatter
        long_body = "word " * 3000
        text = f"""---
citation_key: testPaper2026
paper_id: 123456
---

## Overview
- **研究背景**：测试
- **主要方法**：测试
- **关键结论**：测试
- **研究意义**：测试

## Figure 1. Test
![[0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef.png]]
- **是什么**：测试
- **为什么**：测试
- **怎么做**：测试
- **发现**：测试

{long_body}
"""
        (self.paper_dir / "Figure解读_testPaper2026.md").write_text(text, encoding="utf-8")
        res = audit_single_paper(self.paper_dir)
        self.assertFalse(res["passed"])
        self.assertTrue(any("mandatory non-empty 'title'" in e for e in res["errors"]))

    def _make_valid_png(self, name: str):
        (self.figures_dir / name).write_bytes(b"\x89PNG\r\n\x1a\nfake")

    def test_audit_overview_with_concise_bullets_and_mermaid_td(self):
        (self.paper_dir / "testPaper2026.md").write_text("item", encoding="utf-8")
        img_name = "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef.png"
        self._make_valid_png(img_name)
        long_body = "detail " * 2500
        text = f"""---
title: "A Test Paper Title"
citation_key: testPaper2026
paper_id: 123456
---

## Overview

- **科学问题**：测试科学问题一句话。
- **模型与方法**：测试模型与技术路线一句话。
- **关键发现**：测试定量发现一句话。
- **转化意义**：测试临床意义一句话。

```mermaid
flowchart TD
    A["问题 (Fig. 1)"] --> B["机制 (Fig. 2)"]
```

## Figure 1. Test
![[{img_name}]]
- **是什么**：测试
- **为什么**：测试
- **怎么做**：测试
- **发现**：测试

{long_body}
"""
        (self.paper_dir / "Figure解读_testPaper2026.md").write_text(text, encoding="utf-8")
        res = audit_single_paper(self.paper_dir)
        self.assertTrue(res["passed"], res["errors"])
        self.assertTrue(res["metrics"]["overview_has_mermaid"])
        self.assertEqual(res["warnings"], [])

    def test_audit_overview_warns_missing_mermaid_and_verbose_bullets(self):
        (self.paper_dir / "testPaper2026.md").write_text("item", encoding="utf-8")
        img_name = "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef.png"
        self._make_valid_png(img_name)
        verbose = "很长的背景描述" * 30
        long_body = "detail " * 2500
        text = f"""---
title: "A Test Paper Title"
citation_key: testPaper2026
paper_id: 123456
---

## Overview

- **科学问题**：{verbose}
  1. 嵌套子项
- **模型与方法**：测试
- **关键发现**：测试
- **转化意义**：测试

## Figure 1. Test
![[{img_name}]]
- **是什么**：测试
- **为什么**：测试
- **怎么做**：测试
- **发现**：测试

{long_body}
"""
        (self.paper_dir / "Figure解读_testPaper2026.md").write_text(text, encoding="utf-8")
        res = audit_single_paper(self.paper_dir)
        self.assertTrue(res["passed"])
        self.assertFalse(res["metrics"]["overview_has_mermaid"])
        self.assertTrue(any("missing Mermaid" in w for w in res["warnings"]))
        self.assertTrue(any("too verbose" in w for w in res["warnings"]))
        self.assertTrue(any("nested numbered sub-lists" in w for w in res["warnings"]))

    def test_audit_overview_warns_horizontal_mermaid_lr(self):
        (self.paper_dir / "testPaper2026.md").write_text("item", encoding="utf-8")
        img_name = "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef.png"
        self._make_valid_png(img_name)
        long_body = "detail " * 2500
        text = f"""---
title: "A Test Paper Title"
citation_key: testPaper2026
paper_id: 123456
---

## Overview

- **科学问题**：测试
- **模型与方法**：测试
- **关键发现**：测试
- **转化意义**：测试

```mermaid
flowchart LR
    A["问题"] --> B["结论"]
```

## Figure 1. Test
![[{img_name}]]
- **是什么**：测试
- **为什么**：测试
- **怎么做**：测试
- **发现**：测试

{long_body}
"""
        (self.paper_dir / "Figure解读_testPaper2026.md").write_text(text, encoding="utf-8")
        res = audit_single_paper(self.paper_dir)
        self.assertTrue(res["passed"])
        self.assertTrue(any("horizontal LR" in w for w in res["warnings"]))


    def test_audit_vault_literature_fails_on_zero_byte_root_residual(self):
        vault_dir = self.tmp
        lit_dir = vault_dir / "05 Literature"
        lit_dir.mkdir(parents=True, exist_ok=True)
        pdir = lit_dir / "testPaper2026"
        pdir.mkdir(exist_ok=True)
        (pdir / "testPaper2026.md").write_text("# Note", encoding="utf-8")
        content = (
            '---\ntitle: "Title"\ncitation_key: "testPaper2026"\n---\n'
            '## Overview\n- **维度一**：简介\n- **维度二**：模型\n- **维度三**：机制\n- **维度四**：转化\n\n'
            '```mermaid\nflowchart TD\nA --> B\n```\n' + ("x" * 15000)
        )
        (pdir / "Figure解读_testPaper2026.md").write_text(content, encoding="utf-8")
        (vault_dir / "常规对乙酰氨基酚无效").write_text("", encoding="utf-8")

        res = audit_vault_literature(vault_dir)
        self.assertFalse(res["passed"])
        self.assertIn("常规对乙酰氨基酚无效", res.get("root_residual_files", []))


if __name__ == "__main__":
    unittest.main()
