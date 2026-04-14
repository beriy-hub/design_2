# 如何完成并运行本项目

按下面顺序操作即可跑通「输入教学内容 → 分镜 → Manim 代码 → 渲染视频」。

## 1. 环境准备

```powershell
cd ai_teaching_video_generator
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 2. 配置 LLM（必做）

- **千问**：在 `.env` 中已配置 `LLM_PROVIDER=qwen`、`DASHSCOPE_API_KEY`、`OPENAI_MODEL=qwen-plus` 即可。
- **OpenAI**：在 `.env` 中设置 `OPENAI_API_KEY` 和 `OPENAI_MODEL=gpt-4o-mini`，不要设 `LLM_PROVIDER` 或设为 `openai`。

可参考 `.env.example` 复制为 `.env` 后填写。

## 3. 可选依赖

- **FFmpeg**：需要「多场景拼接」时，请安装并加入 PATH。
- **Manim**：已通过 `requirements.txt` 安装；若命令行找不到 `manim`，可设置环境变量 `MANIM_CMD` 指向可执行文件。

## 4. 运行方式

可在 **项目目录内** 或 **上级目录 D:\\A** 下执行（`.env` 会从项目内自动加载）。

### 方式 A：Streamlit 网页（推荐）

在项目目录下：

```powershell
streamlit run frontend/streamlit_app.py
```

在 **D:\\A** 下：

```powershell
cd D:\A
streamlit run ai_teaching_video_generator/frontend/streamlit_app.py
```

在页面中依次：输入教学内容 → **Generate Storyboard** → **Generate Manim Code** → **Render Video** → 右侧预览视频。

### 方式 B：命令行

在项目目录下：

```powershell
python main.py --demo
python main.py --text "解释什么是进程与线程，并给出对比。" --render
```

在 **D:\\A** 下：

```powershell
cd D:\A
python ai_teaching_video_generator/main.py --demo
python ai_teaching_video_generator/main.py --text "你的教学内容" --render
```

说明：从 D:\\A 运行时，生成的视频会落在 **当前目录** 的 `outputs`（即 D:\\A\\outputs）。

## 5. 常见问题

| 现象 | 处理 |
|------|------|
| 报错「缺少千问/OpenAI API Key」 | 检查 `.env` 中 `DASHSCOPE_API_KEY` 或 `OPENAI_API_KEY`，千问需同时有 `LLM_PROVIDER=qwen` |
| 找不到 `manim` | 确认 `pip install manim` 成功，或设置 `MANIM_CMD` |
| 拼接失败 | 安装 FFmpeg 并加入 PATH，或在界面关闭「多场景拼接」 |
| 想用 LLM 润色代码 | 在 `.env` 中设置 `USE_LLM_CODER=1` |

完成以上步骤后，项目即可从教学文本生成分镜、Manim 代码并渲染出视频。
