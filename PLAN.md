# 彼岸の論文（v3）

引き継ぎ: `~/.claude/projects/-Users-mizukishirai/memory/handoff-retracted-papers-redo.md`・意味: `MEANING.md`・設計: `DESIGN.md`

## ゴール宣誓
祝福日時: 2026-12-25 07:48（瑞樹「祝福」）
正典の所在: 本節が正典（祝福時のチャットの文はドラフト。以降の照合は本節に対して行う）

このタスクが終わったら、こうなってる:
- 「100 年前の彼岸のころの気温は、今は彼岸から何日ずれた日に来るか」に、秋と春の日数で答えた新しい論文が 1 本できている。見分けられなかったら、そのまま書いてある
- 「ことわざが正しかった（正しくなかった）」とは、どこにも書いていない
- 出すかどうかを瑞樹が決めるだけの状態になっている

具体的に、こうなってへんかったら失敗:
- **F1. ことわざの意味の紙と設計票が、計算の結果より先に保存されていて、そのあと書き換わっていない**
  - 判定根拠: このフォルダの git の記録（`MEANING.md`・`DESIGN.md`・`results/results.json`）
  - 生成コマンド: `python3 -I ~/claude/analysis/higan-v3/check/goal.py F1`
- **F2. もう一度計算しても同じ数が出て、論文の数が全部その計算から入っている**
  - 判定根拠: `results/results.json`・`paper/manuscript.md`・`paper/template.md`
  - 生成コマンド: `python3 -I ~/claude/analysis/higan-v3/check/goal.py F2`
- **F3. 論文が長さの予算（要旨 250 語・本文 3,000 語・表と図 5・文献 30）に収まっている**
  - 判定根拠: `paper/manuscript.md`
  - 生成コマンド: `python3 -I ~/claude/analysis/higan-v3/check/goal.py F3`
- **F4. 撤回した版があること・同じ地点の別の測り方の結果を前に見ていたことが、論文に書いてある**
  - 判定根拠: `paper/manuscript.md`
  - 生成コマンド: `python3 -I ~/claude/analysis/higan-v3/check/goal.py F4`
- **F5. いきさつを知らない係 2 人が、最後の原稿と、この問いと、ことわざの原文だけを読んで、2 人とも「問いに答えている」「ことわざの意味を曲げていない」「正しいとは言い切っていない」と判定している**
  - 判定根拠: `check/reader-1.txt`・`check/reader-2.txt`（係の答えそのまま。頭に読んだ原稿の sha256）
  - 生成コマンド: `python3 -I ~/claude/analysis/higan-v3/check/goal.py F5`

成果物: `~/claude/analysis/higan-v3/`（設計票・計算・論文の PDF）。公開と投稿は宣誓の外で、瑞樹の許しをもらってから。

## ロードマップ
| 節目 | 出る物 |
|---|---|
| 1 設計 | 意味の紙・設計票・宣誓の祝福 |
| 2 データ | 日平均気温は higan-v2 で取った物を使う。照らす用に気象庁の平年値の頁 156 枚（数分） |
| 3 計算 | 試験 → 本番 1 回 → `results/` |
| 4 書く | 言うこと → 瑞樹に見せる → 原稿 |
| 5 確かめ | 数字・文献・外の目・F5 の係 → 白眼 → 公開の許し |

- やらんこと: 合格の線・日数や期間の総当たり・地点を増やす・前の 2 つの版の直し
- NG のとき: 係が「ずれている」と言ったら、部分を変えずに瑞樹に戻す。計算のあとに測り方を変えない
