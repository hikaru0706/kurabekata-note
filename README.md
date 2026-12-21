# 比べ方を読む（kurabekata-note）

「その差は、学習の揺れより大きいか」を、論文 11 本とモデルの説明ページで読むサイト。例はヘルクラネウムの巻物の墨の検出（ink_9um を種 7 本で学習した手元の測定）。

- 公開: https://kurabekata-note.web.app （Firebase `fukuoka-cs-study` の Hosting サイト `kurabekata-note`、相乗り）
- 8 ページ: トップ / maki（巻物と墨）/ jushou（受賞モデル）/ yure（学習の揺れ）/ juni（順位の揺れ）/ kukan（少ない回数で示す）/ tamesu（やり直しを試す）/ bunken（文献）

## 作り

- `src/*.html` … 各ページの本文（先頭のコメントが title と description）。`<!--include: fig/xxx.svg-->` で図を差し込む
- `src/_head.html` … 共通の head（BIZ UDP の明朝・ゴシック、IBM Plex Mono、KaTeX）
- `tools/figs.py` → `src/fig/hikaku.svg`（種の揺れ・受賞作の差・2 つの工夫）・`maki.svg`（仮想の巻き戻し）。数字は `~/personal/vesuvius-ink/out/results.jsonl` を読むだけ
- `public/lab/tamesu.js` … やり直しの画面（点 = μ + b_s + d·[工夫] + ε）。`tools/verify.py` が同じ式で表の数字を出す
- `research/*.md` … 原文の読みのメモ（variance・rankings・reporting・herculaneum・modelcards）。数字と引用の出どころ、未確認の印
- `build.py` … `src` → `public`（ナビ・前後リンク・OGP、最後に ops の seo.py）。`--no-seo` で seo.py を飛ばす
- `tools/og/og.html` → headless Chrome で 1200×630 に撮って `public/og.png`

## 公開

```
python3 -I tools/figs.py && python3 build.py
npx firebase-tools deploy --only hosting --project fukuoka-cs-study   # サンドボックスの外で
```

pv.js と姉妹リンクは build が残す（初回は ops の add-pv.py と grow.put_nav を当てた）。
