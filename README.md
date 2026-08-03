# 🧬 Bioinfo-Codereader

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Gemini API](https://img.shields.io/badge/AI-Gemini%20Flash-orange)](https://deepmind.google/technologies/gemini/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Bioinfo-Codereader 是一个基于大语言模型（LLM）的自动化代码解析与文档生成工具，专为生物信息学分析脚本设计。它能够读取您的生信代码（如 R, Python, Bash 等），并借助 AI 自动生成带有详细解释、侧边栏导航和交互式高亮功能的精美 HTML 文档。

---

## ✨ 核心特性

*   **🤖 自动化逻辑概览**：通过 [LiteLLM](https://github.com/BerriAI/litellm) 接入大模型，逐文件分析代码逻辑、输入输出与统计算法，并分章节生成结构化概述。
*   **💻 沉浸式代码阅读**：原生支持 R、Bash、Python 等语言的 VS Code 风格语法高亮，所有代码块默认支持一键展开/收起，保持页面整洁。
*   **🔍 参数动态追踪**：点击解释区的高亮关键参数（如阈值、变量名），页面会自动在原代码块中触发同名变量的闪烁追踪，方便对照阅读。（该功能待完善）
*   **📄 纯本地静态生成**：输出的 HTML 文件为纯静态单文件，内置左侧目录（TOC）导航，无需部署服务器，直接双击即可在任何浏览器中获得完整的交互体验。

---

## 🛠️ 安装与配置

1. **克隆仓库**
   ```bash
   git clone https://github.com/zhihengxue18-del/Bioinfo-Codereader.git
   cd Bioinfo-Codereader
   ```

2. **安装依赖**
   请确保您已安装 Python 环境，并安装所需的库（包括脚本中使用的 `litellm` 以及您选择的LLM的依赖库）：
   ```bash
   pip install litellm
   pip install google-generativeai  # Gemini
   pip install openai  # Chatgpt, Deepseek
   ...
   ```

---

## 🚀 快速上手

1. **配置脚本**
   打开项目主脚本，在 `# ================= 配置区 =================` 中修改以下信息：
   - `MODEL_NAME`: 填入您选择的大模型名称（例如`'gemini/gemini-flash-latest'`, `'openai/gpt-4o'`, `'deepseek/deepseek-chat'`）。
   - `GEMINI_API_KEY`: 填入您的 Gemini API Key（或根据需求切换为 OpenAI、DeepSeek 等其他模型相应的 Key）。
   - `INPUT_FILES`: 填入您需要解析的生信代码文件路径列表（例如 `['./scripts/deseq2_analysis.Rmd', './scripts/fastqc.sh']`）。
   - `OUTPUT_FILE`: 指定生成的 HTML 文档保存路径（例如 `'./docs/GLORI_sgRNA_design.html'`）。

3. **运行解析**
   ```bash
   python Bioinfo-Codereader.py
   ```
   *(注：可将 Bioinfo-Codereader.py 替换为您的实际脚本文件名)*

4. **查看结果**
   解析完成后，直接在浏览器中打开生成的 `.html` 文件即可阅读详尽的生信代码说明文档。

---

## ⚙️ 进阶配置

- **网络代理**：如果您所在的网络环境需要代理才能访问大模型 API，请取消注释并配置代理：
  ```python
  os.environ['HTTP_PROXY'] = 'http://127.0.0.1:7890'
  os.environ['HTTPS_PROXY'] = 'http://127.0.0.1:7890'
  ```
- **自定义 Prompt**：您可以在 `system_instruction` 变量中修改系统提示词，引导模型更关注特定的生信业务逻辑（例如单细胞分析、RNA-seq 等）或调整输出风格。

---

## 🤝 参与贡献

欢迎提交 Issue 和 Pull Request 来完善这个工具！如果你有针对特定生信流程（如 m6A-seq、单细胞分析等）的系统提示词（System Prompt）优化建议，也非常欢迎分享。

---

## 📄 开源协议

本项目基于 [MIT License](https://www.google.com/search?q=LICENSE) 开源，你可以自由地用于个人研究及实验室内部项目。
