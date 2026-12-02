# 02 Fork 全部並驗證

依賴：01
大小：M

## 目標

37 個儲存庫全部 Fork 到 jokersosmart，並逐一確認是真正的 Fork，不是同名巧合。

## done-when

- 37 個全部回報已 Fork
- 驗證方式是讀 `parent` 或 `source` 欄位，不是比名字

## 驗收證據

```text
forks_ok: 37
```

來源：`data/fork-verification.csv`，另附 `docs/fork-verification.md`。

## 備註

五個 Fork 名稱與上游不同：grill_me_skills、skills-1、skills-2、agent-skills-1、agent-skills-2。原因是帳號內已有同名專案。
