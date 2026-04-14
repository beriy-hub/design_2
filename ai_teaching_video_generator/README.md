# AI Teaching Video Generator (Manim + Multi-Agent)

把自然语言教学内容自动转换为**分镜脚本（Storyboard JSON）**、**可运行的 Manim 动画代码**，并在本地渲染为视频，可通过 Streamlit 网页端一键生成与预览。

## 功能概览

- **Planner Agent**：使用 LangChain + 提示词模板，将教学文本转为结构化分镜（JSON）。
- **Coder Agent**：将分镜转换为可执行的 Manim 脚本（基于模板，支持可选 LLM 细化）。
- **Composer Module**：保存脚本、调用 Manim 渲染、可选使用 FFmpeg 拼接多个场景视频。
- **Streamlit 前端**：输入教学内容 → 生成分镜 → 生成代码 → 渲染视频 → 在线预览。

## 目录结构

```
ai_teaching_video_generator/
├── agents/
│   ├── planner_agent.py
│   └── coder_agent.py
├── modules/
│   ├── storyboard_schema.py
│   ├── manim_templates.py
│   └── composer.py
├── frontend/
│   └── streamlit_app.py
├── utils/
│   ├── llm.py
│   └── file_utils.py
├── main.py
├── requirements.txt
└── README.md
```

## 环境准备

### 1) 安装依赖

建议使用虚拟环境：

```bash
cd ai_teaching_video_generator
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2) 配置 LLM（OpenAI / 千问二选一）

#### 方案 A：OpenAI（默认）

设置环境变量（推荐）：

```powershell
$env:OPENAI_API_KEY="YOUR_KEY"
$env:OPENAI_MODEL="gpt-4o-mini"
```

或创建 `.env`（本项目会自动读取）：

```env
OPENAI_API_KEY=YOUR_KEY
OPENAI_MODEL=gpt-4o-mini
```

#### 方案 B：千问（DashScope OpenAI 兼容模式）

设置环境变量（推荐）：

```powershell
$env:DASHSCOPE_API_KEY="YOUR_DASHSCOPE_KEY"
$env:OPENAI_MODEL="qwen-plus"
```

或 `.env`：

```env
DASHSCOPE_API_KEY=YOUR_DASHSCOPE_KEY
OPENAI_MODEL=qwen-plus
```

#### 推荐：使用统一配置文件

项目根目录已提供 `.env.example`，你可以：

- 复制为 `.env`
- 填入你的 `DASHSCOPE_API_KEY`（或 `OPENAI_API_KEY`）
- 然后直接运行 Streamlit / main.py（项目会自动读取 `.env`）

### 3) 安装 FFmpeg（可选但推荐）

如果你希望拼接多场景视频，确保命令行可用 `ffmpeg`。

### 4) Manim 渲染说明

Manim 在首次使用时可能需要额外系统依赖（如 LaTeX/字体等）。本 demo 默认尽量使用不依赖 LaTeX 的元素，但不同系统仍可能需要你按 Manim 官方文档补齐依赖。

## 运行方式

### 方式 A：启动 Streamlit 前端（推荐）

```bash
streamlit run frontend/streamlit_app.py
```

在页面中：

- 输入教学内容
- 点击 **Generate Storyboard**
- 点击 **Generate Manim Code**
- 点击 **Render Video**
- 预览视频

### 方式 B：命令行跑 demo

```bash
python main.py --demo
```

或直接用你自己的内容：

```bash
python main.py --text "解释什么是进程与线程，并给出对比。"
```

## LLM 示例提示词（项目内已内置）

### Planner Prompt（生成分镜 JSON）

- 目标：把教学文本拆成多个场景（scene），每个场景包含标题、画面描述、动画方式、旁白与时长
- 输出：严格 JSON 数组，字段固定：`scene_id,title,visual_description,animation,narration,duration`

### Coder Prompt（可选，用于细化代码）

- 目标：在**模板生成**基础上，进一步用自然语言补全更贴合内容的动画细节
- 约束：必须输出可运行的 Manim 脚本，包含 `Scene1/Scene2/...` 类，且不引入额外第三方库

启用方式：设置环境变量 `USE_LLM_CODER=1`。

## 常见问题

- **渲染失败 / 找不到 manim**：确保已安装 `manim`，并且命令行能直接执行 `manim`。你也可以设置 `MANIM_CMD` 指向可执行文件。
- **拼接失败 / 找不到 ffmpeg**：确保安装 FFmpeg 并加入 PATH；或在界面中关闭拼接。

## 免责声明

本项目是一个可运行的最小可用 demo（MVP）。真实生产系统还需要更强的脚本安全隔离、资源配额、音频 TTS、字幕对齐、更丰富的模板库与质量评估等。

