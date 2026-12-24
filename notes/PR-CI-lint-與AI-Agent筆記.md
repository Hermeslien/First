# PR、CI、Lint 與 AI Agent 開發

## 一句話總結

**PR 是提出變更的地方，CI 是自動檢查變更的系統，Lint 是其中一項檢查。**

## 三個概念

| 概念 | 是什麼 | 回答的問題 |
|---|---|---|
| **PR**（Pull Request） | 請求把一個分支的變更合併到另一個分支，供人討論與審查（GitLab 稱為 Merge Request） | 這個改動該不該合併？ |
| **CI**（Continuous Integration，持續整合） | 頻繁整合程式碼，並在每次推送或開 PR 時自動建置與測試 | 合併後會不會壞掉？ |
| **Lint** | 不執行程式，直接分析原始碼，找出可疑寫法、潛在錯誤與風格問題 | 程式寫得有沒有明顯毛病？ |

常見工具：Python 用 Ruff，JavaScript／TypeScript 用 ESLint。

## 三者的關係

```mermaid
flowchart TD
    A[修改程式碼] --> B[本機執行 lint 與測試]
    B --> C[推送分支並開 PR]
    C --> D[CI 自動執行：lint、型別檢查、測試、建置]
    D -->|失敗| A
    D -->|通過| E[人工 Code Review]
    E -->|要求修改| A
    E -->|核准| F[合併到主分支]
```

- Lint 可以在本機跑，也可以放進 CI。
- CI 的結果會顯示在 PR 上。
- 可以設定分支保護規則，要求 CI 通過且有人核准才能合併。

## 簡單範例（GitHub Actions）

檔案位置：`.github/workflows/ci.yml`

```yaml
name: CI
on: pull_request
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install ruff pytest
      - run: ruff check .   # lint
      - run: pytest         # 測試
```

> 注意：專案裡至少要有一個測試，否則 `pytest` 會回傳錯誤碼 5，CI 會顯示失敗。

## 為什麼對 AI Agent 開發重要

這裡有兩種情境：**用 Agent 寫程式**，以及**開發 Agent 本身**。

### 用 Agent 寫程式

1. **提供回饋迴路**：Agent 可以「修改 → 檢查 → 讀錯誤訊息 → 再修正」，不只靠自己判斷對錯。
2. **設下護欄**：Agent 產出速度快，也可能自信地寫錯。CI 用一致的標準把關。
3. **保留人類監督**：Agent 開 PR 而不是直接改主分支，人可以在合併前審查。
4. **方便追蹤與復原**：每次改了什麼、為什麼改，都有紀錄。

### 開發 Agent 本身

- Prompt、工具定義、模型版本的變更，也可以透過 PR 審查。
- CI 除了一般測試，還可以跑 **Evals**（評估測試），檢查 Agent 的行為是否退步。
- LLM 輸出有隨機性，Evals 通常要跑多次，看通過率或分數，不只看單次結果。

## 注意事項

- **CI 通過不代表程式正確**，它只能驗證有被檢查到的部分。
- **防止 Agent「作弊」**：例如刪掉測試、加上忽略 lint 的註解，或修改 CI 設定。審查時要特別留意。
- **限制權限**：Agent 和 CI 只給必要的權限與密鑰。PR 內容或 issue 文字可能藏有 prompt injection（提示詞注入）。

## 記憶法

> Lint 抓毛病，CI 自動把關，PR 讓人決定要不要收。
