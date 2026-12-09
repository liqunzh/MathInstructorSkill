# 数学讲题教师 · Math Instructor

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

[查看或编辑 SKILL.md](SKILL.md) · [下载 ZIP 安装包](math-instructor.zip?raw=true)

把数学题打出来，或上传一道题的照片，再告诉助手学生读几年级。完整解答先展示原题和题图，紧接着醒目列出各小问的标准答案，然后讲解过程，最后检验结果。聊天回复和 HTML 讲义使用同一顺序，讲义保存在工作区中，方便以后复习。

讲义中的标题、答案、讲解、检验和图注都使用提问时的语言；也可以明确指定另一种语言。

想先看看讲义样式？打开随包的简体中文样张即可预览。同一道题里有矩形底面图、标出遮挡棱的长方体，以及标出最大值的函数图。[示例讲义 · 底面周长一定，怎样使体积最大？](assets/lesson.html)

## 安装

从项目取得 [math-instructor.zip](math-instructor.zip)。压缩包内是完整的 `math-instructor/` 文件夹，包含 `SKILL.md`、讲义样张 `assets/lesson.html` 和历史索引脚本 `scripts/history.py`。各工具只需按下面对应的一节安装一次。

### ChatGPT

1. 在侧边栏打开 **插件（Plugins）**，在插件目录中选 **技能（Skills）→ 添加（Add）→ 从电脑上传（Upload from your computer）**。
2. 在上传窗口选择本项目的技能包。如果选择器要求文件夹，解压并选择内层的 `math-instructor`。等扫描完成，按界面提示完成安装，在「已安装」中确认。如果当前上传器不接受该包，可用 **添加 → 通过聊天创建**，附上解压出的 Skill 指令、样张和历史页脚本，按原目录结构创建技能。
3. 开一个新对话，发送下方的文字题示例。若当前会话能写入你以后仍可直接打开的工作目录，可在该目录连续归档；普通聊天可以先用来讲题。

OpenAI 列出的适用工作空间包括 Business、Enterprise、Healthcare 和 Edu，入口还受工作空间设置影响。如果看不到「技能」或没有上传权限，可以在当前对话粘贴 `SKILL.md` 正文来讲题和预览；没有可持久写入工作区的聊天不能归档文件。需要保存时，请切换到有文件写入权限的工作区。[ChatGPT 技能官方说明](https://help.openai.com/zh-hans-cn/articles/20001066-skills-in-chatgpt)

### Claude Cowork

1. 在 Claude 桌面端打开 **Plugins → Add → Upload plugin**，选择 `math-instructor.zip`。若侧栏显示 **Customize**，则走 **Customize → Skills → + → Create skill → Upload a skill**，选择同一个 ZIP。
2. 在 **Your plugins** 或旧版技能列表中找到 `math-instructor`，确认已启用。若缺少入口，检查设置中的 **Code execution and file creation**（部分版本显示 **Create and edit files**）；团队工作空间还可能需要管理员开放自定义技能。
3. 在 Cowork 新建任务，选择可持久写入的本地工作区，发题并说明“请讲解并归档讲义”。任务完成后可直接打开工作区里的本地页。

[Claude 技能使用说明](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [自定义技能的打包格式](https://support.claude.com/en/articles/12512198-creating-custom-skills)

### GitHub Copilot（VS Code）

1. 用 VS Code 打开想要存放讲义的工作区，在工作区根目录创建 `.github/skills/`（如已存在则直接使用）。
2. 解压 `math-instructor.zip`，将整个 `math-instructor` 文件夹复制到该目录。安装后应能看到 `.github/skills/math-instructor/SKILL.md`，旁边有 `assets/` 和 `scripts/`。
3. 打开 Copilot Chat，选择 **Agent**，新开对话并输入 `/math-instructor` 后接题目，或直接说“用 math-instructor 讲这道题并归档”。生成的讲义可从工作区的 `lessons/` 分类目录打开，历史索引位于归档根目录。

[GitHub Copilot 的 Agent Skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [VS Code 中的安装与调用](https://code.visualstudio.com/docs/agent-customization/agent-skills)

### 腾讯 WorkBuddy

1. 在左侧进入 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**。
2. 拖入 `math-instructor.zip`，或选择解压后的 `math-instructor` 文件夹。导入完成后，在「已安装」里确认技能已开启。
3. 新建任务时选择可持久写入的工作区。在对话中输入“用 math-instructor 给六年级学生讲下面的题，并将讲义归档”，再粘贴题目或附图。完成后直接打开工作区里的本地页。

[WorkBuddy 技能安装说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [工作空间说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Permission-Modes)

## 日常使用

**讲一道文字题。** 直接发送这句话即可试用。讲义应说明为什么要把 24 平均分成三份，并算出还剩 16 支。

> 请用 math-instructor 给四年级学生讲这道题：一盒彩笔有 24 支，小宁送给同学其中的三分之一。盒里还剩多少支？请画线段图并归档讲义。

**讲一道图片题。** 在支持读图的会话里附上照片或截图，把题干和图形标注拍全。若只需讲其中一道，指明题号即可。助手若只能看到预览，会在讲义中标记“原图待补”，此时补传图片文件或给出本地路径就能补进原讲义。

> 请给初二学生讲照片里的第 3 题。图中有我的铅笔草稿，请指出我是从哪一步开始算错的，把订正过程归档。

**按学生的进度调整。** 可以指定方法，例如“用五年级学过的算术方法”或“画出函数图，解释交点的意义”。也可以先说“只给第一步提示”，自己尝试后再说“把完整解法补进刚才的讲义”。补充旧题时沿用原归档目录和日期。

## 保存与复习

选择一个可以持续读写的文件夹作为归档根目录。如果指定的路径已经是 `lessons/`，它的上一级就是归档根目录。

先查看 `lessons/` 下的直接子目录名称，再按题目的主考点语义匹配已有分类。没有匹配分类时放入 `general/`；也可以在 `lessons/` 下预先建立自定义分类目录。每道题单独归档为 `lessons/<分类>/YYYY-MM-DD-题目简称/lesson.html`。同名新题在目录名后加后缀；补充旧题时沿用原目录和原日期。

上传的每张原图和讲解时绘制的图都保存在题目目录中，打开 `lesson.html` 即可一起查看。要单独分享一道题，复制整个题目目录即可。

归档根目录中的 `instruction-history.html` 会按本地日期从新到旧列出每道题的时间、题目类型和一句话说明；点击说明可直接打开对应讲义。它也兼容 `lessons/` 下旧版平铺的 HTML 讲义。打开本地页无须下载。

```text
归档根/
├── lessons/
│   ├── 几何/
│   │   └── 2026-12-09-体积最大值/
│   │       ├── lesson.html
│   │       ├── 原题照片.jpg
│   │       └── 函数图.svg
│   └── general/
└── instruction-history.html
```

归档时，历史页标题使用本次讲义的语言，已有记录的题型和摘要保留原文。要手动重建，可在归档根目录用 Python 3.8 或更新版本运行 `python "<Skill目录>/scripts/history.py" .`。没有 Python 时，助手也可以用工作区的文件工具生成历史页。

## Fork 后修改

在 GitHub 点击 **Fork** 创建自己的副本。在副本首页打开 `SKILL.md`，点击铅笔图标即可修改讲题指令。源码按用途放在仓库根目录：

- [SKILL.md](SKILL.md) 定义怎样读题、选择讲法、画图和归档。
- [assets/lesson.html](assets/lesson.html) 是 HTML 讲义样张，可以修改版式或绘图示例。
- [scripts/history.py](scripts/history.py) 生成按日期分组的讲解记录页。

要把修改提供给安装者，在本地克隆自己的 Fork，运行以下命令，将源码加入 Git 暂存区并生成 `math-instructor.zip`。

```sh
git add -A -- SKILL.md assets scripts
python tools/package_skill.py
git add -- math-instructor.zip
```

提交并推送这些改动后，其他人就可以从你的 Fork 下载更新后的安装包。
