<div align="center">

<img src="assets/banner.zh.png" alt="花生 Huasheng" width="100%">

<p></p>

在 Codex、Claude Code 或终端里，一句话做出能发布的视频；<br>
也可以开发自己的视频创作工作流，发布到花生给所有人用。

[官网](https://www.huasheng.cn) · [安装 hs](https://github.com/huasheng-labs/huasheng-cli/blob/main/docs/install.md) · [开发工作流](https://github.com/huasheng-labs/huasheng-flows)

</div>

---

| 你想做什么 | 从这里开始 |
|---|---|
| **做视频**：写稿、分镜、配音、找画面、出片，用对话修改 | [**huasheng-cli**](https://github.com/huasheng-labs/huasheng-cli)：命令行工具 `hs`，也能接入 Codex、Claude Code、Cursor 等 AI 客户端 |
| **开发工作流**：把一类视频的做法写成程序，让别人也能用 | [**huasheng-flows**](https://github.com/huasheng-labs/huasheng-flows)：教程、SDK 规范、可运行的示例工作流和公共组件 |
| **在 DeepSeek Harness 里做视频** | [**dsh-huasheng**](https://github.com/huasheng-labs/dsh-huasheng)：和 agent 一起定选题、写稿，规划、报价、进度和成片预览都在侧边面板里看 |

### 安装

**交给 AI**：在 Codex、Claude Code、Cursor 等助手里，点下面代码块右上角的复制按钮，把这段发给它：

```text
请帮我安装花生命令行 hs，并把它接入你自己。按当前系统执行：

macOS / Linux：curl -fsSL https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.sh | sh
Windows PowerShell：irm https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.ps1 | iex
Windows CMD：powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.ps1 | iex"

装好后运行 hs docs read connect --lang zh，按里面的说明把 hs 接入你所在的客户端，需要重开会话就告诉我。然后运行 hs auth login，把登录地址给我，由我在浏览器里确认。最后用 hs account 查一次我的账号和积分余额，确认能用。这一步不要创建视频，也不要花积分。
```

**自己动手**：

macOS / Linux：

```bash
curl -fsSL https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.sh | sh
hs auth login
```

Windows，在 PowerShell 里：

```powershell
irm https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.ps1 | iex
hs auth login
```

用 npm 安装（`npm install -g @huasheng-labs/hs`）和其它方式见[安装指南](https://github.com/huasheng-labs/huasheng-cli/blob/main/docs/install.md)。装好后想让助手帮你做视频或开发工作流，每一步该怎么对它说，都写在各篇指南里。

<details>
<summary><b>English</b></summary>

<br>

**Huasheng is an AI agent for video creation.** Describe a video in Codex, Claude Code or your terminal and get one you can publish, or build your own Flow and publish it on Huasheng for everyone.

| You want to | Start here |
|---|---|
| **Make videos**: script, storyboard, narration, footage and export, revised by conversation | [**huasheng-cli**](https://github.com/huasheng-labs/huasheng-cli): the `hs` command-line tool, also usable from Codex, Claude Code, Cursor and other AI clients |
| **Build Flows**: turn how you make one kind of video into a program others can use | [**huasheng-flows**](https://github.com/huasheng-labs/huasheng-flows): tutorials, SDK specifications, runnable example Flows and shared components |
| **Make videos in DeepSeek Harness** | [**dsh-huasheng**](https://github.com/huasheng-labs/dsh-huasheng): plan topics and scripts with the agent; review the plan, quote, progress and preview in a side panel |

**Ask your AI assistant**: in Codex, Claude Code, Cursor or another assistant, copy this block (button at its top right) and send it:

```text
Please install the Huasheng CLI (hs) and connect it to yourself. Run the command for this system:

macOS / Linux: curl -fsSL https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.sh | sh
Windows PowerShell: irm https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.ps1 | iex
Windows CMD: powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.ps1 | iex"

Then run hs docs read connect and follow it to connect hs to the client you are running in; tell me if I need to start a new session. Next run hs auth login and give me the sign-in address so I can approve it in my browser. Finally run hs account to check my account and credit balance. Do not create any video or spend credits in this step.
```

**Do it yourself**:

macOS / Linux:

```bash
curl -fsSL https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.sh | sh
hs auth login
```

Windows, in PowerShell:

```powershell
irm https://raw.githubusercontent.com/huasheng-labs/huasheng-cli/main/install.ps1 | iex
hs auth login
```

To install with npm (`npm install -g @huasheng-labs/hs`) or another way, see the [install guide](https://github.com/huasheng-labs/huasheng-cli/blob/main/docs/install.en.md). Each guide also gives what to say to your assistant for every step.

</details>

---

<div align="center">

[![huasheng-cli](https://img.shields.io/github/stars/huasheng-labs/huasheng-cli?style=social)](https://github.com/huasheng-labs/huasheng-cli)
[![huasheng-flows](https://img.shields.io/github/stars/huasheng-labs/huasheng-flows?style=social)](https://github.com/huasheng-labs/huasheng-flows)
[![dsh-huasheng](https://img.shields.io/github/stars/huasheng-labs/dsh-huasheng?style=social)](https://github.com/huasheng-labs/dsh-huasheng)

<p></p>

问题和建议请在对应仓库提 issue · Questions and suggestions: open an issue in the matching repository

</div>
