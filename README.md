# Math Instructor

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

[View or edit SKILL.md](SKILL.md) · [Download the ZIP package](math-instructor.zip?raw=true)

Type a math problem or upload a photo and tell the assistant the student's grade. Both the chat reply and the saved HTML lesson start with the original problem and its diagrams, followed by a highlighted answer to each part, a step-by-step explanation, and a check. Open the HTML file in your browser to review it offline.

The lesson uses the language you ask in, including headings, worked steps, checks, and diagram labels. You can also request a different language. The bundled sample is in Simplified Chinese and shows how the same box problem can be explained with a rectangle, a three-dimensional drawing, and a graph. [Sample HTML lesson](assets/lesson.html)

## Installation

Get [math-instructor.zip](math-instructor.zip). The archive contains the complete `math-instructor/` folder, including `SKILL.md`, the sample lesson at `assets/lesson.html`, and the history index script at `scripts/history.py`. Install it once using the instructions for your tool below.

### ChatGPT

1. In the sidebar, open **Plugins**, then choose **Skills → Add → Upload from your computer**.
2. Select this project's skill package in the upload dialog. If the file picker asks for a folder, extract the ZIP and select the inner `math-instructor` folder. Wait for the scan to finish, follow the on-screen instructions, and confirm that the skill appears under **Installed**. If the current uploader does not accept the package, use **Add → Create with chat** and attach the extracted skill instructions, sample lesson, and history script. Ask it to keep the same folder structure.
3. Start a new conversation and send the text-problem example below. If the current session can write to a working directory you can reopen later, you can archive lessons there. A regular chat can still explain problems.

OpenAI lists Business, Enterprise, Healthcare, and Edu as eligible workspaces. Availability also depends on workspace settings. If you do not see **Skills** or lack upload permission, paste the contents of `SKILL.md` into the current conversation to try a lesson. To save lessons for later, choose a workspace where the assistant can write files. [Official ChatGPT Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude Cowork

1. In the Claude desktop app, open **Plugins → Add → Upload plugin** and select `math-instructor.zip`. If the sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill** and select the same ZIP.
2. Find `math-instructor` under **Your plugins** or the older skills list, and confirm it is enabled. If the options are missing, check **Code execution and file creation** in settings (some versions call it **Create and edit files**). Team workspaces may also require an administrator to enable custom skills.
3. Create a task in Cowork, choose a local workspace with persistent write access, and send a problem with the instruction “Please explain this problem and archive the lesson.” When the task is done, open the local page in the workspace.

[Claude skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Packaging custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)

### GitHub Copilot (VS Code)

1. Open the workspace where you want to store lessons in VS Code. Create `.github/skills/` in the workspace root, or use it if it already exists.
2. Extract `math-instructor.zip` and copy the entire `math-instructor` folder into `.github/skills/`. After installation, you should see `.github/skills/math-instructor/SKILL.md`, alongside `assets/` and `scripts/`.
3. Open Copilot Chat, select **Agent**, start a new conversation, and enter `/math-instructor` followed by the problem. You can also say, “Use math-instructor to explain this problem and archive the lesson.” Generated lessons are saved in categorized folders under `lessons/`. The history index is in the archive root.

[GitHub Copilot Agent Skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [Installing and invoking skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)

### Tencent WorkBuddy

1. In the left sidebar, go to **Experts · Skills · Connectors → Skills → Add skill → Upload skill**.
2. Drop in `math-instructor.zip`, or select the extracted `math-instructor` folder. After import, confirm the skill is enabled under **Installed**.
3. Create a task and choose a workspace with persistent write access. In the chat, enter “Use math-instructor to explain the following problem to a sixth-grade student and archive the lesson,” then paste the problem or attach an image. When finished, open the local page in the workspace.

[WorkBuddy skill installation guide](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [Workspaces guide](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Permission-Modes)

## Everyday use

**Explain a text problem.** Send the prompt below to try it. The lesson should explain why 24 is divided into three equal groups and find that 16 pencils are left.

> Please use math-instructor to explain this problem to a fourth-grade student: A box contains 24 colored pencils. Xiaoning gives one third of them to a classmate. How many pencils are left in the box? Please draw a bar model and archive the lesson.

**Explain a problem from an image.** In a session that supports image understanding, attach a photo or screenshot with the full problem and diagram labels visible. If you want help with just one problem, specify its number. If the assistant can only see a preview, it will mark the image as “original image needed” in the lesson. You can then upload the image file or provide its local path to add it to the existing lesson.

> Please explain problem 3 in the photo to an eighth-grade student. The image includes my pencil notes. Point out the first step where my work goes wrong, and archive the correction.

**Adapt to the student's progress.** You can request a particular method, such as “use arithmetic methods learned in fifth grade” or “draw a function graph and explain what the intersection means.” You can also ask, “Give me only the first hint,” try it yourself, and then say, “Add the complete solution to the lesson we just started.” When adding to an archived problem, keep using its original folder and date.

## Save and review lessons

Choose a folder with persistent read and write access as the archive root. If the path you provide is already `lessons/`, its parent folder is the archive root.

The assistant matches each problem's main topic to an existing folder under `lessons/`, using `general/` when none fits. You can create your own category folders in advance. Each problem gets a file at `lessons/<category>/YYYY-MM-DD-short-problem-name/lesson.html`. A suffix distinguishes new problems with the same name. Follow-up explanations use the original folder and date.

Each uploaded original image and each diagram drawn for the explanation is saved in the problem folder. Open `lesson.html` to view them together. To share one problem, copy its entire folder.

Open `instruction-history.html` in the archive root to browse problems by local date, newest first. Each entry shows the time, problem type, and a one-sentence summary. Click the summary to open the lesson. The page title follows the language of the lesson being archived. Earlier entries keep their original wording, including older HTML lessons stored directly under `lessons/`.

```text
archive-root/
├── lessons/
│   ├── geometry/
│   │   └── 2026-12-09-maximum-volume/
│   │       ├── lesson.html
│   │       ├── problem-photo.jpg
│   │       └── function-graph.svg
│   └── general/
└── instruction-history.html
```

The assistant updates the history page when archiving. To rebuild it manually, run `python "<Skill directory>/scripts/history.py" .` from the archive root with Python 3.8 or later. If Python is unavailable, the assistant can also generate the history page using the workspace's file tools.

## Fork and customize

Click **Fork** on GitHub to create your own copy. Open `SKILL.md` on your fork's home page and click the pencil icon to edit the lesson instructions. Source files are organized by purpose in the repository root:

- [SKILL.md](SKILL.md) defines how to read problems, choose an explanation method, draw diagrams, and archive lessons.
- [assets/lesson.html](assets/lesson.html) is the sample HTML lesson. You can change its layout or diagram examples.
- [scripts/history.py](scripts/history.py) generates the date-grouped lesson history page.

To make your changes available to users, clone your fork locally and run these commands to stage the source files and build `math-instructor.zip`:

```sh
git add -A -- SKILL.md assets scripts
python tools/package_skill.py
git add -- math-instructor.zip
```

Commit and push the changes, and others can download the updated package from your fork.
