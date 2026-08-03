import os
from litellm import completion

# ================= 配置区 =================
MODEL_NAME = 'gemini/gemini-flash-latest'  # LiteLLM 的模型名称规范：通常包含服务商前缀（如 gemini/、openai/、deepseek/）
# LiteLLM 自动从环境变量中读取对应服务商的 API Key。如果您想使用其他的大模型，只需换成对应的变量名，如 "OPENAI_API_KEY"
os.environ["GEMINI_API_KEY"] = "YOUR_API_KEY_HERE"  # 请在此处替换为实际的 API Key

# 【代理配置】
# os.environ['HTTP_PROXY'] = 'http://127.0.0.1:7890'
# os.environ['HTTPS_PROXY'] = 'http://127.0.0.1:7890'

INPUT_FILES = [
    YOUR_INPUT_FILE_PATH_1, 
    YOUR_INPUT_FILE_PATH_2,
    YOUR_INPUT_FILE_PATH_3  # 请在此处替换为实际的输入文件路径列表
] 

OUTPUT_FILE = YOUR_OUTPUT_FILE_PATH_HERE  # 请在此处替换为实际的输出 HTML 文件路径
# ==========================================

# 将概述要求集成到系统提示词中，让模型在处理每个文件时首先输出 overview
system_instruction = '''你是一个资深的生物信息学专家。请对输入的完整生信分析脚本代码进行逐个解析。
要求：
1. 仅使用纯 HTML 格式输出，不要包含 ```html 等 Markdown 标记。不要输出任何不可见的换行符字面量（如打印 "\\n"）。
2. 在输出的最顶部，首先提供一个对该文件代码的全局概述区块，格式强制如下：
   <div class="overview-section">
       <h2>🌟 文件功能概述</h2>
       <p>简明扼要地概括该文件的核心处理逻辑、输入输出文件以及涉及的关键统计算法或流程。</p>
   </div>
3. 随后进行具体分析，代码块必须包裹在 <pre><code class="language-r"> (如果是 R/Rmd) 或对应语言标签中。若代码篇幅较长，请根据功能逻辑合理穿插代码块与解释。
4. 解释部分必须包裹在可折叠标签中，格式如下：
   <details open class="explanation-details">
       <summary>点击展开/收起</summary>
       <div class="explanation-content">
           <p>解释该脚本的核心逻辑、流程步骤以及关键参数的意义...</p>
       </div>
   </details>
5. 在解释中，将重要的变量名、函数名或参数名使用 <strong><code class="param-highlight">参数名</code></strong> 包裹，方便用户识别。
6. 除了概览区块的 <h2> 之外，不要自创 <h1> 标签，直接从上述的结构开始输出。'''


def analyze_full_file(file_content, file_name):
    user_prompt = f"当前解析的文件：{file_name}\n以下是脚本的所有代码：\n\n{file_content}"
    
    # 组装为 OpenAI 风格的对话列表
    messages = [
        {"role": "system", "content": system_instruction},
        {"role": "user", "content": user_prompt}
    ]
    
    try:
        response = completion(
            model=MODEL_NAME,
            messages=messages,
            temperature=0.2
        )
        reply_text = response.choices[0].message.content
        return reply_text.replace('```html', '').replace('```', '')
    except Exception as e:
        print(f"  ❌ 模型调用出现异常: {e}")
        return f"<p style='color:red;'>⚠️ 模型调用解析出错：{e}</p>"

def main():
    print("🚀 开始生成生信分析文档...")
    
    html_header = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>生信代码解析文档</title>
    <!-- 引入 VS Code 风格的代码高亮 CSS -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/vs2015.min.css">
    <style>
        :root {
            --bg-color: #f0f2f5;
            --text-color: #333;
            --sidebar-width: 300px;
            --theme-blue: #3498db;
            --theme-orange: #e67e22;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            line-height: 1.6;
            color: var(--text-color);
            margin: 0;
            padding: 0;
            background-color: var(--bg-color);
            display: flex;
        }
        /* 字体：等宽字体 */
        pre, code {
            font-family: Consolas, Monaco, "Courier New", monospace !important;
        }
        
        /* 左侧目录栏 */
        .sidebar {
            width: var(--sidebar-width);
            height: 100vh;
            background: #2c3e50;
            color: #ecf0f1;
            position: fixed;
            overflow-y: auto;
            padding: 20px;
            box-sizing: border-box;
            box-shadow: 2px 0 5px rgba(0,0,0,0.1);
        }
        .sidebar h2 {
            font-size: 1.2rem;
            border-bottom: 1px solid #34495e;
            padding-bottom: 10px;
            margin-top: 0;
        }
        .sidebar ul {
            list-style: none;
            padding: 0;
        }
        .sidebar li {
            margin-bottom: 10px;
        }
        .sidebar a {
            color: #bdc3c7;
            text-decoration: none;
            font-size: 0.95rem;
            display: block;
            padding: 6px 10px;
            border-radius: 4px;
            transition: background 0.2s, color 0.2s;
        }
        .sidebar a:hover {
            background: #34495e;
            color: #fff;
        }
        /* 右侧主内容区 */
        .main-content {
            margin-left: var(--sidebar-width);
            padding: 40px;
            width: calc(100% - var(--sidebar-width));
            box-sizing: border-box;
            max-width: 1200px;
        }
        .page-title { 
            color: #2c3e50; 
            border-bottom: 3px solid var(--theme-blue); 
            padding-bottom: 10px; 
            margin-bottom: 30px; 
        }
        
        /* 概述区块样式 */
        .overview-section {
            background-color: #e8f4fd;
            padding: 20px 25px;
            margin-bottom: 30px;
            border-radius: 8px;
            border-left: 5px solid var(--theme-blue);
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        }
        .overview-section h2 {
            margin-top: 0;
            color: #2c3e50;
            font-size: 1.3rem;
            margin-bottom: 10px;
        }
        
        .file-section { 
            background-color: #fff; 
            padding: 30px; 
            margin-bottom: 40px; 
            border-radius: 8px; 
            box-shadow: 0 4px 12px rgba(0,0,0,0.08); 
            border-top: 4px solid var(--theme-orange); 
        }
        .file-title { 
            color: var(--theme-orange); 
            margin-top: 0; 
            border-bottom: 1px dashed #ccc; 
            padding-bottom: 10px; 
        }
        
        /* 文本解释折叠区 */
        .explanation-details {
            background-color: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 6px;
            margin: 15px 0;
            padding: 10px 15px;
        }
        .explanation-details summary {
            font-weight: bold;
            color: #2c3e50;
            cursor: pointer;
            outline: none;
            user-select: none;
        }
        .explanation-details summary:hover {
            color: var(--theme-blue);
        }
        .explanation-content {
            margin-top: 15px;
            padding-top: 15px;
            border-top: 1px dashed #ced4da;
        }

        /* 代码折叠区样式 */
        .code-details {
            background-color: #1e1e1e; /* 适配 vs2015 黑色主题 */
            border-radius: 6px;
            margin: 15px 0;
            padding: 10px 15px;
            box-shadow: inset 0 1px 4px rgba(0,0,0,0.2);
        }
        .code-details summary {
            color: #a3b8cc;
            cursor: pointer;
            font-weight: bold;
            outline: none;
            user-select: none;
            margin-bottom: 10px;
            padding-bottom: 8px;
            border-bottom: 1px dashed #444;
            font-size: 0.95em;
        }
        .code-details summary:hover {
            color: #fff;
        }
        .code-details pre {
            margin: 0;
            border-radius: 0;
            box-shadow: none;
            padding: 0;
        }

        .param-highlight {
            background-color: #ffeaa7;
            color: #d35400;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 0.9em;
            cursor: pointer;
            transition: background 0.2s;
        }
        .param-highlight:hover {
            background-color: #fdcb6e;
        }
        /* JS 动态高亮特效类 */
        .active-highlight {
            animation: pulse 1.5s infinite;
            background-color: #55efc4 !important;
            color: #000 !important;
        }
        @keyframes pulse {
            0% { box-shadow: 0 0 0 0 rgba(85, 239, 196, 0.7); }
            70% { box-shadow: 0 0 0 5px rgba(85, 239, 196, 0); }
            100% { box-shadow: 0 0 0 0 rgba(85, 239, 196, 0); }
        }
    </style>
</head>
<body>
    <!-- 左侧导航栏 -->
    <aside class="sidebar">
        <h2>📑 脚本列表</h2>
        <ul id="toc-list"></ul>
    </aside>

    <!-- 主内容区 -->
    <main class="main-content">
        <h1 class="page-title">GLORI sgRNA 设计</h1>
'''

    html_footer = '''
    </main>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/languages/r.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/languages/bash.min.js"></script>

    <script>
        document.addEventListener("DOMContentLoaded", function() {
            
            // 动态为暴露在外的代码块包裹折叠逻辑
            document.querySelectorAll("pre").forEach(pre => {
                const details = document.createElement("details");
                details.open = true; // 默认展开状态
                details.className = "code-details";
                
                const summary = document.createElement("summary");
                summary.innerHTML = "点击展开/收起";
                
                // 替换 DOM 结构
                pre.parentNode.insertBefore(details, pre);
                details.appendChild(summary);
                details.appendChild(pre);
            });

            // 1. 初始化代码高亮
            hljs.highlightAll();

            // 2. 动态生成左侧脚本目录 (TOC)
            const tocList = document.getElementById("toc-list");
            const fileSections = document.querySelectorAll(".file-section");
            
            fileSections.forEach((section, index) => {
                const titleElement = section.querySelector(".file-title");
                if (titleElement) {
                    const sectionId = "file-" + index;
                    section.id = sectionId;
                    
                    const fileName = titleElement.textContent.replace("📜", "").trim();
                    
                    const li = document.createElement("li");
                    const a = document.createElement("a");
                    a.href = "#" + sectionId;
                    a.textContent = fileName;
                    li.appendChild(a);
                    
                    tocList.appendChild(li);
                }
            });
        });

        // 3. 点击解释区的参数高亮代码中的同名变量
        document.addEventListener("click", function(e) {
            if (e.target.classList.contains("param-highlight")) {
                const term = e.target.textContent;
                
                document.querySelectorAll(".active-highlight").forEach(el => el.classList.remove("active-highlight"));
                e.target.classList.add("active-highlight");
                
                const parentSection = e.target.closest(".file-section");
                if (parentSection) {
                    const codeSpans = parentSection.querySelectorAll("code span");
                    codeSpans.forEach(span => {
                        if (span.textContent.includes(term)) {
                            span.classList.add("active-highlight");
                            setTimeout(() => span.classList.remove("active-highlight"), 3000);
                        }
                    });
                }
                setTimeout(() => e.target.classList.remove("active-highlight"), 3000);
            }
        });
    </script>
</body>
</html>
'''

    with open(OUTPUT_FILE, 'w', encoding='utf-8') as out_file:
        out_file.write(html_header)
        
        for file_path in INPUT_FILES:
            if not os.path.exists(file_path):
                print(f"⚠️ 跳过不存在的文件：{file_path}")
                continue

            file_name = os.path.basename(file_path)
            print(f"\n📁 正在处理: {file_name}")
            
            with open(file_path, 'r', encoding='utf-8') as f:
                full_content = f.read()

            if len(full_content.strip()) == 0:
                print("  ⚠️ 文件为空，跳过...")
                continue
                
            out_file.write(f"\n    <div class='file-section'>\n")
            out_file.write(f"        <h1 class='file-title'>📜 脚本：<code>{file_name}</code></h1>\n")
            
            try:
                analysis_result = analyze_full_file(full_content, file_name)
                out_file.write(f"        {analysis_result}\n")
                print("  ✓ 解析完成")
            except Exception as e:
                print(f"  ❌ 失败: {e}")
                out_file.write(f"        <p style='color:red;'>⚠️ 解析错误：{e}</p>\n")

            out_file.write(f"    </div>\n")

        out_file.write(html_footer)

    print(f"\n🎉 解析文档生成完毕！请在浏览器中打开：{OUTPUT_FILE}")

if __name__ == "__main__":
    main()