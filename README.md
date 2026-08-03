# Bioinfo Codereader

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Gemini API](https://img.shields.io/badge/AI-Gemini%20Flash-orange)](https://deepmind.google/technologies/gemini/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

这是一个基于 Python 和大语言模型（Gemini）构建的自动化生信代码解析工具。它可以将零散的生物信息学分析流程脚本（如 R、Python、Bash）一键转化为**交互式、带有 AI 逻辑解析的 HTML 文档**，极大提升实验室内部代码交接、组会汇报以及数据处理流程复盘的效率。

---

## ✨ 核心特性

*   **🤖 自动化逻辑概览**：在处理每个脚本时，AI 会自动提炼代码的核心处理逻辑、输入输出以及关键统计算法，并在文档顶部生成结构化概述。
*   **💻 沉浸式代码阅读**：原生支持 R、Bash、Python 等语言的 VS Code 风格语法高亮，所有代码块默认支持一键展开/收起，保持页面整洁。
*   **🔍 参数动态追踪**：点击解释区的高亮关键参数（如阈值、变量名），页面会自动在原代码块中触发同名变量的闪烁追踪，方便对照阅读。
*   **📄 纯本地静态生成**：输出的 HTML 文件为纯静态单文件，无需部署服务器，直接双击即可在任何浏览器中获得完整的交互体验。

---

## 🛠️ 安装与配置

### 1. 环境依赖

确保你的系统中已安装 Python 3.8 或更高版本。克隆本仓库后，安装必需的依赖库：

```bash
git clone [https://github.com/zhihengxue18-del/Bioinfo-Codereader.git](https://github.com/zhihengxue18-del/Bioinfo-Codereader.git)
cd bioinfo-script-parser
pip install google-generativeai
```

### 2. API 密钥配置

本工具依赖 AI API 进行代码解析。请在代码中赋予，或者通过设置环境变量的方式引入密钥：

**Linux / macOS (Bash/Zsh):**

Bash

```
export GEMINI_API_KEY="你的_API_KEY"  # 以Gemini为例
```

**Windows (PowerShell):**

PowerShell

```
$env:GEMINI_API_KEY="你的_API_KEY"
```

*如果你在受限网络环境下运行，可以在脚本的配置区增加代理设置（`HTTP_PROXY` / `HTTPS_PROXY`）。*

## 🚀 快速使用

1. 打开 `bioinfo_reader.py`。
2. 修改 `INPUT_FILES` 列表，填入你需要解析的生信脚本绝对路径或相对路径。
3. 修改 `OUTPUT_FILE`，指定生成的 HTML 文档保存路径。
4. 在终端中运行脚本：

Bash

```
python bioinfo_reader.py
```

运行完成后，终端会输出 `🎉 交互式解析文档生成完毕！`，直接在浏览器中打开目标 HTML 文件即可预览。

## 💡 示例场景

假设你正在处理一份 RNA-seq 的差异表达分析流程。你可以将预处理、DESeq2 分析、火山图绘制的代码分成几个独立的 `.R` 脚本。

将这些脚本路径传入 `bioinfo_reader.py` 后，工具会自动为你生成一个完整的 HTML 报告流水线。AI 会准确指出每个脚本中例如 `padj < 0.05` 或 `log2FoldChange` 等关键参数的生物学与统计学意义，并将它们转化为可点击追踪的高亮标签。

## 🤝 参与贡献

欢迎提交 Issue 和 Pull Request 来完善这个工具！如果你有针对特定生信流程（如 m6A-seq、单细胞分析等）的系统提示词（System Prompt）优化建议，也非常欢迎分享。

## 📄 开源协议

本项目基于 [MIT License](https://www.google.com/search?q=LICENSE) 开源，你可以自由地用于个人研究及实验室内部项目。
