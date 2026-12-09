# 數學解題教師 · Math Instructor

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

[查看或編輯 SKILL.md](SKILL.md) · [下載 ZIP 安裝包](math-instructor.zip?raw=true)

輸入一道數學題，或上傳題目照片，再告訴助手學生就讀年級。完整解答會先呈現原題與題目圖示，接著醒目列出各小題的標準答案，再說明解題過程，最後驗算結果。聊天回覆與 HTML 講義都依照這個順序；講義會儲存在工作區，方便日後複習。講義 HTML 會使用你提出請求時所用的語言，除非你明確指定其他語言；這也適用於標題、步驟、驗算內容和圖示標籤。隨附的範例講義目前使用簡體中文。

想先看看講義版面嗎？開啟隨附範例即可預覽。範例題目包含矩形底面圖、標示遮擋邊的長方體，以及標示最大值的函數圖。[範例講義 · 底面周長固定，怎樣使體積最大？](assets/lesson.html)

## 安裝

從專案下載 [math-instructor.zip](math-instructor.zip)。壓縮檔內含完整的 `math-instructor/` 資料夾，包含 `SKILL.md`、講義範例 `assets/lesson.html`，以及歷史索引指令碼 `scripts/history.py`。各工具只要依照下列對應章節安裝一次即可。

### ChatGPT

1. 在側邊欄開啟 **Plugins（外掛）**，在外掛目錄中選擇 **Skills（技能）→ Add（新增）→ Upload from your computer（從電腦上傳）**。
2. 在上傳視窗選擇本專案的技能套件。如果選擇器要求指定資料夾，請先解壓縮，再選擇內層的 `math-instructor`。等待掃描完成後，依照介面提示完成安裝，並在「已安裝」中確認。如果目前的上傳器不接受此套件，可使用 **Add（新增）→ Create with chat（透過聊天建立）**，附上解壓縮後的 Skill 指令、範例和歷史頁面指令碼，並依照原本的資料夾結構建立技能。
3. 開啟新對話，傳送下方的文字題範例。如果目前的對話可寫入你日後仍能直接開啟的工作資料夾，就可以持續在該資料夾歸檔；一般聊天也可先用來講解題目。

OpenAI 列出的適用工作區包括 Business、Enterprise、Healthcare 和 Edu，功能入口也會受到工作區設定影響。如果看不到「技能」或沒有上傳權限，可以在目前的對話中貼上 `SKILL.md` 全文來講解題目和預覽；無法持續寫入工作區的聊天則不能歸檔檔案。需要儲存時，請切換到有檔案寫入權限的工作區。[ChatGPT 技能官方說明](https://help.openai.com/zh-hans-cn/articles/20001066-skills-in-chatgpt)

### Claude Cowork

1. 在 Claude 桌面版開啟 **Plugins → Add → Upload plugin**，選擇 `math-instructor.zip`。如果側邊欄顯示 **Customize**，請改走 **Customize → Skills → + → Create skill → Upload a skill**，並選擇同一個 ZIP 檔。
2. 在 **Your plugins** 或舊版技能清單中找到 `math-instructor`，確認技能已啟用。如果找不到入口，請檢查設定中的 **Code execution and file creation**（部分版本會顯示 **Create and edit files**）；團隊工作區也可能需要管理員開放自訂技能。
3. 在 Cowork 建立新任務，選擇可持續寫入的本機工作區，提供題目並說明「請講解並歸檔講義」。任務完成後，就能直接開啟工作區中的本機頁面。

[Claude 技能使用說明](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [自訂技能的打包格式](https://support.claude.com/en/articles/12512198-creating-custom-skills)

### GitHub Copilot（VS Code）

1. 使用 VS Code 開啟要存放講義的工作區，在工作區根目錄建立 `.github/skills/`（如果已存在則直接使用）。
2. 解壓縮 `math-instructor.zip`，將整個 `math-instructor` 資料夾複製到該目錄。安裝完成後，應可看到 `.github/skills/math-instructor/SKILL.md`，旁邊還有 `assets/` 和 `scripts/`。
3. 開啟 Copilot Chat，選擇 **Agent**，開始新對話並輸入 `/math-instructor`，接著貼上題目；也可以直接說「用 math-instructor 講解這道題並歸檔」。生成的講義可從工作區的 `lessons/` 分類資料夾開啟，歷史索引則位於歸檔根目錄。

[GitHub Copilot 的 Agent Skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [在 VS Code 中安裝與呼叫](https://code.visualstudio.com/docs/agent-customization/agent-skills)

### 騰訊 WorkBuddy

1. 在左側進入 **專家·技能·連接器 → 技能 → 新增技能 → 上傳技能**。
2. 拖入 `math-instructor.zip`，或選擇解壓縮後的 `math-instructor` 資料夾。匯入完成後，在「已安裝」中確認技能已啟用。
3. 建立新任務時，選擇可持續寫入的工作區。在對話中輸入「用 math-instructor 為六年級學生講解下面的題目，並將講義歸檔」，再貼上題目或附上圖片。完成後即可直接開啟工作區中的本機頁面。

[WorkBuddy 技能安裝說明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [工作區說明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Permission-Modes)

## 日常使用

**講解文字題。** 直接傳送這句話即可試用。講義應說明為什麼要把 24 平均分成三份，並算出還剩 16 支。

> 請用 math-instructor 為四年級學生講解這道題：一盒彩色筆有 24 支，小寧送給同學其中的三分之一。盒子裡還剩多少支？請畫線段圖並歸檔講義。

**講解圖片題。** 在支援讀取圖片的對話中附上照片或截圖，拍攝時請包含完整題目和圖形標示。如果只需要講解其中一題，請指出題號。如果助手只能看到預覽，會在講義中標示「原圖待補」；此時只要補上圖片檔或提供本機路徑，就能補進原講義。

> 請為國二學生講解照片中的第 3 題。圖中有我的鉛筆草稿，請指出我是從哪一步開始算錯的，並將訂正過程歸檔。

**配合學生的學習進度調整。** 可以指定方法，例如「用五年級學過的算術方法」或「畫出函數圖，解釋交點的意義」。也可以先說「只給第一步提示」，自己嘗試後再說「把完整解法補進剛才的講義」。補充舊題時，請沿用原本的歸檔資料夾和日期。

## 儲存與複習

選擇一個可持續讀寫的資料夾作為歸檔根目錄。如果指定的路徑本身已是 `lessons/`，其上一層就是歸檔根目錄。

先查看 `lessons/` 下的直接子資料夾名稱，再依照題目的主要考點語意比對既有分類。沒有相符分類時，放入 `general/`；也可以事先在 `lessons/` 下建立自訂分類資料夾。每道題目分別歸檔為 `lessons/<分類>/YYYY-MM-DD-題目簡稱/lesson.html`。新題目名稱相同時，請在資料夾名稱後加上後綴；補充舊題時，沿用原本的資料夾和日期。

歸檔講義時，請依序放入原題及其圖示、醒目標示的答案、解說，以及驗算內容。每張上傳的原圖和講解過程繪製的圖都會儲存在題目資料夾中，開啟 `lesson.html` 即可一起查看。若要單獨分享一道題目，請複製整個題目資料夾。

歸檔根目錄中的 `instruction-history.html` 會依本機日期由新到舊列出每道題目的時間、題型和一句話說明；點選說明即可開啟對應講義。它也相容於 `lessons/` 下舊版、未分資料夾的 HTML 講義。開啟本機頁面不需要下載。

```text
歸檔根目錄/
├── lessons/
│   ├── 幾何/
│   │   └── 2026-12-09-體積最大值/
│   │       ├── lesson.html
│   │       ├── 原題照片.jpg
│   │       └── 函數圖.svg
│   └── general/
└── instruction-history.html
```

歸檔時，歷史頁的標題會採用本次講義的語言，之前的解題摘要則保留原文。若要手動重建，請在歸檔根目錄使用 Python 3.8 或更新版本執行 `python "<Skill目錄>/scripts/history.py" .`。如果沒有 Python，助手也可以使用工作區的檔案工具產生歷史頁面。

## Fork 後修改

在 GitHub 點選 **Fork** 建立自己的副本。在副本首頁開啟 `SKILL.md`，點選鉛筆圖示即可修改講題指令。原始碼依用途放在儲存庫根目錄：

- [SKILL.md](SKILL.md) 定義如何讀題、選擇講解方式、繪圖和歸檔。
- [assets/lesson.html](assets/lesson.html) 是 HTML 講義範例，可以修改版面或繪圖範例。
- [scripts/history.py](scripts/history.py) 會產生依日期分組的講解記錄頁面。

若要提供修改後的版本給安裝者，請在本機複製自己的 Fork，執行以下指令，將原始碼加入 Git 暫存區並產生 `math-instructor.zip`。

```sh
git add -A -- SKILL.md assets scripts
python tools/package_skill.py
git add -- math-instructor.zip
```

提交並推送這些變更後，其他人就能從你的 Fork 下載更新後的安裝套件。
