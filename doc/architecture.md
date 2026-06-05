# Android Civilization Flow — アーキテクチャ

## 概要

Android ecosystem の拡張（上段）と AOSP 開発活動（下段）を、上下同期した 1 本のタイムラインで可視化する単一ページの Canvas 2D アプリ。Docker + nginx で静的配信する。

## ディレクトリ構成

```text
android-civilization-flow/
├── PROMPT.md
├── README.md
├── CONVERSATION.md
├── Dockerfile
├── docker-compose.yml
├── nginx.conf
├── .gitignore
├── doc/
│   ├── architecture.md      # 本ファイル
│   └── data-notes.md        # データ由来・象徴表現の範囲
└── src/
    ├── index.html           # 本体（Canvas 2D 描画 + HUD/オーバーレイ）
    ├── summary.html         # 補助素材（プロンプト要約）
    ├── narration-script.json
    └── data/
        └── android-timeline.json  # 前処理済み時系列データ
```

## 使用ライブラリ

| ライブラリ | 用途 | 備考 |
|---|---|---|
| なし（Vanilla JS） | 全描画・状態管理 | 外部依存ゼロ。Canvas 2D + DOM オーバーレイのみ |
| Canvas 2D API | stacked area graph / 文明流 / パーティクル | `<canvas id="scene">` 1 枚に上下段を描画 |
| HTML + CSS | タイトル・HUD・凡例・イントロ/CTA オーバーレイ | テキストの鮮明さ確保のため DOM 側に配置 |
| nginx (alpine) | 静的配信 | `templates/nginx.conf` 準拠 |

外部 CDN/ネットワーク取得は行わない（`data/android-timeline.json` を `fetch` するが、同梱の inline fallback があるため file:// でも動作する）。

## コンテナレベルのデータフロー

```mermaid
flowchart LR
    subgraph Build
        SRC[src/ index.html, summary.html, data/*.json]
        NGINXCONF[nginx.conf]
    end
    SRC -->|COPY| IMG[nginx:alpine image]
    NGINXCONF -->|COPY| IMG
    IMG --> CT[Container: android-civilization-flow]
    CT -->|port 8890 -> 80| BR[Chrome / 録画]
    BR -->|GET /| INDEX[index.html]
    BR -->|GET /data/android-timeline.json| DATA[(timeline JSON)]
```

## モジュールレベルのデータフロー

```mermaid
flowchart TD
    DATA[android-timeline.json<br/>frames: year/ecosystem/domains] --> SAMPLE[sampleArr 補間器]
    CLOCK[requestAnimationFrame<br/>elapsed -> t] --> PHASE[Timeline Controller<br/>hook / intro / sweep / CTA]
    PHASE --> YEARF[yearF 補間値]
    YEARF --> SAMPLE
    PHASE --> PRESSURE[release pressure<br/>year fraction]
    SAMPLE --> ECO[drawEcosystem<br/>stacked area + leading edge]
    SAMPLE --> ENERGY[development energy]
    SAMPLE --> DOMACT[domain activity 0-100<br/>per Core OS / Runtime / ... / AI-ML]
    DOMACT --> FLOW[drawFlow<br/>full-width tree: trunk + branches to edges<br/>commit particles / rim contributors / bursts]
    PRESSURE --> FLOW
    ENERGY --> FLOW
    YEARF --> BURST{year crossing?}
    BURST -->|yes| TRIG[triggerBurst + flash]
    TRIG --> FLOW
    SAMPLE --> HUD[updateHUD<br/>year / categories / domains / pressure / energy]
    PHASE --> OVL[overlays<br/>title / intro / mid-telop / CTA]
```

## タイムライン（1 ループ = 約 33.5s）

| 区間 | フェーズ | 内容 |
|---|---|---|
| 0.0–3.0s | HOOK | 完成形（2026 の全 ecosystem + 文明流）を表示。巨大タイトル「Android はどう世界OSになった？」。0 秒目から脈動・粒子流。 |
| 3.0–6.4s | INTRO | 「上段=世界への拡張 / 下段=AOSP 開発文明」「device=文明圏 / commit=光粒 / branch=支流 / release=巨大同期」を提示。3.4s から年送り開始。 |
| 3.4–29.0s | SWEEP | 2008→2026 を線形に走査。年境界ごとに release バースト。pressure が各年で上昇→境界で解放。mid-telop を要所で表示。 |
| 29.4–33.5s | CTA | 「世界中のデバイスを支える文明」「あなたの端末も Android？」「次はどの OS 文明を見る？」 |

## 同期設計

- 上段 stacked graph の現在年（leading edge）と下段 HUD の年、文明流の状態は同一の `yearF` から導出され、常に同期する。
- `release`（整数年の境界）で `triggerBurst()` が呼ばれ、下段に光輪、画面全体に `flash` を発生させる（上下同時パルス）。
- 新カテゴリの登場（凡例の `.on` 切替）と domain activity の増加は同じ年データから派生する。

## 検証用フリーズ機能

`index.html?t=<秒>` で指定秒のフレームに固定描画できる（CSS トランジションも無効化）。ヘッドレス撮影による各フェーズ検証用で、本番再生（パラメータなし）には影響しない。
