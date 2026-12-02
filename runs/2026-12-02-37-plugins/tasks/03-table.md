# 03 總表與下載指令

依賴：01、02
大小：S

## 目標

一份人可以讀的總表，一份機器可以讀的資料，一行指令可以下載全部。

## done-when

- `docs/repos-master-list.md` 存在且含 37 列
- `scripts/clone-all.sh` 實跑 37 個全部成功
- GitHub raw 網址回 200

## 驗收證據

```text
37 個新下載、0 個已存在、0 個失敗
real 0m57s
3.8G /tmp/full
coach raw 200
```

來源：2026-12-02 的實跑紀錄，clone 後目錄 37 個。

## 備註

`codebase-memory-mcp` 一個就佔 1.7 GB，將近一半。想先試用的人可以先跳過它。
