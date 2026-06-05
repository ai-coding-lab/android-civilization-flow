# Android Civilization Flow

Android ecosystem の拡張（上段）と、その裏で動き続ける AOSP 開発活動（下段）を、上下同期した 1 本のタイムラインで描く YouTube Shorts 向けビジュアライザ。Android を「単なる OS」ではなく「世界へ広がる巨大ソフトウェア文明」として観察する映像体験。

> Visualizes Android's expansion across phones, TVs, cars, watches and IoT (top) alongside the pulse of AOSP development activity (bottom), as a single synchronized "civilization" timeline for a 9:16 YouTube Short.

## 画面構成

- **上段 — Android Ecosystem Growth**: Smartphone / Tablet / TV / Automotive / Watch / IoT の登場・拡張を stacked area graph で表現（象徴的な文明圏マップ）。
- **下段 — AOSP Development Civilization**: **横軸＝時間（上段と同期）の git ネットワークグラフ**。1000+ の repo をサブシステム単位の **約20本のカテゴリ系統（レーン）** に束ね、中央の **Core OS 本流（mainline）** から各系統が登場年に**枝分かれ（branch）**、短命の feature ブランチは**合流（merge）**で戻る。レーン上を **commit の光粒**が流れ、**release** では縦の閃光で一斉同期。背景の微細な **repo ダスト**と HUD の **repos / branches / merges カウンタ**で「本当は 1000+ ある」規模を示す。表現仕様は [`doc/flow-representation.md`](doc/flow-representation.md)。
- **HUD**: 現在年 / 文明圏数 / active domains / release pressure / development energy を常時アニメーション。

## 実行

```bash
docker compose up -d --build
# ブラウザで http://localhost:8890/ を開く（9:16 縦長）
```

停止:

```bash
docker compose down
```

## ポート

| サービス | ポート |
|---|---|
| android-civilization-flow | 8890 → 80 |

## データについて

数値は **象徴表現** であり、市場シェア・端末台数・実 commit 数の厳密値ではない。時系列の骨格は Android の公開リリース年表と各 ecosystem の登場年という実事実に基づく。詳細は [`doc/data-notes.md`](doc/data-notes.md) を参照。

## 技術

- Vanilla JS + Canvas 2D（外部ライブラリ依存ゼロ）
- DOM/CSS オーバーレイ（タイトル・HUD・凡例・イントロ/CTA）
- Docker + nginx(alpine) 静的配信
- アーキテクチャ詳細: [`doc/architecture.md`](doc/architecture.md)
