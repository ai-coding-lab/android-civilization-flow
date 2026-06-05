# 要求仕様: Android Civilization Flow

## 概要

AOSP (Android Open Source Project) の開発履歴と Android ecosystem の成長を、「巨大ソフトウェア文明の拡張」として可視化する YouTube Shorts 向けWebアプリを作成する。

Git リポジトリ解説ではなく、Android が世界中のスマホ・TV・車・時計・IoT を支える文明へ広がっていく様子と、その裏側で動き続ける巨大開発活動を同時に見せる。

## 目的

- Android を単なるOSではなく、世界へ広がる巨大文明として表現する
- 上段で ecosystem の広がり、下段で AOSP 開発活動の内部エネルギーを見せる
- 視聴者に「世界中のデバイスを支える文明」「生きているOS」「人類の共同作業」を直感させる
- 技術解説ではなく、文明観察・SFドキュメンタリーのような映像体験にする

## 動画仕様

- YouTube Shorts
- 9:16 縦動画、1080x1920想定
- 長さ: 30秒前後
- 上段: Android ecosystem growth
- 下段: Android development civilization
- 映像主体、テロップは最小限
- ASMR 的な気持ちよさを優先

## データと表現上の注意

- AOSP の repo / branch / commit は、個別の技術説明ではなく開発エネルギーとして抽象化する
- Android ecosystem のカテゴリ拡張は、公開情報・リリース年表・実装時に用意したデータに基づく
- 上段の stacked graph は、実シェアや実台数の厳密比較ではなく、Android ecosystem の登場・拡張フェーズを表す象徴的な文明圏マップとして扱う
- device数・シェア・commit数などの具体数字を出す場合は、取得データまたは前処理結果に基づくこと
- データが揃わないカテゴリは「活動領域の拡張」として表現し、台数・シェアを断定しない
- データ取得が難しい場合は、デモ用の時系列データを生成してよい。ただし `doc/` に「実データ由来か、デモ生成か」「推定・象徴表現の範囲」を明記する
- Android TV / Android Auto / AAOS / Wear OS などは、直接的な因果ではなく ecosystem の広がりとして表現する

## メインコンセプト

Android は単なる OS ではなく、世界へ広がる巨大文明。

下段の Git 情報は「文明の血流」「文明エネルギー」として抽象化する。repo 名やcommit hashを大量表示せず、開発密度・release前の圧力・merge統合を、川・神経網・都市光・血流のように描く。

## 画面構成

### 上段: Android Ecosystem Growth

画面上半分に、Android ecosystem の拡張を stacked graph 風に表示する。

このグラフは市場シェア・端末台数の厳密な積み上げではなく、「Android文明がどの領域へ広がったか」を見せる象徴的な文明圏マップとする。具体数字を表示する場合のみ、公開データまたは出典付きデータに基づける。

| 軸 | 内容 |
|---|---|
| 横軸 | 時系列 |
| 縦軸 | ecosystem の広がり・カテゴリ別の存在感（象徴表現） |
| カテゴリ | Smartphone / Tablet / TV / Automotive / Watch / IoT |

#### 演出

- 2008年付近は Smartphone が中心
- その後、Tablet / TV / Watch / Automotive / IoT へ文明が拡張していく
- Android Green を基調に、カテゴリごとに自然な色分けをする
- カテゴリが増えるたびに、都市の区画が増えるような発光・増殖演出を入れる

#### イベント例

- Android 1.0
- Android 4.x
- Android TV
- Android Auto / AAOS
- Wear OS
- AI/ML 時代の端末内知能

イベント名は少数に絞り、視聴者が読める短さにする。

### 下段: Android Development Civilization

画面下半分に、AOSP 全体の開発活動を一本の巨大な「文明流」として表示する。

| 表現 | 意味 |
|---|---|
| 流れの幅 | repo数・branch数・開発範囲 |
| 色 | commit密度・activity |
| 支流 | branch activity |
| 中央への吸収 | merge / release統合 |
| 振動 | chaos / entropy / release前の圧力 |
| 光の爆発 | releaseイベント |

#### 状態

- 平常時: 青〜緑、滑らか、安定
- release前: 赤化、太化、激しい枝分かれ、微振動、merge増加
- release後: 急に安定し、青〜緑へ戻る

## 下段 Layer 1: Civilization Domains

repo を個別表示せず、カテゴリへ集約する。

カテゴリ例:

- Core OS
- Runtime
- Native
- Media
- Automotive
- TV
- AI/ML

activity が高いカテゴリは発光し、文明内の地区が活性化するように見せる。

## 下段 Layer 2: Civilization Flow

AOSP 全体の開発エネルギーを、Git graph そのものではなく「川」「血流」「神経網」として描写する。

- branch は支流
- merge は中央へ吸収される光流
- release は巨大イベント
- commit は小さな光粒
- contributor は外部から文明へ流入するエネルギー

## 下段 Layer 3: Civilization Pressure

別グラフに分けず、Layer 2 に統合する。

chaos / entropy は以下で表現する。

- ノイズ
- 振動
- turbulence
- 発光
- pulse
- 色温度の上昇

## 機能要件

### 必須機能

1. **0秒目フレーム設計**
   - 0秒目から上段の ecosystem graph と下段の文明流が動いている
   - ローディング・黒画面・タイトルだけの静止画は禁止
   - 巨大テロップ例: 「Android はどう世界OSになった？」
   - 0秒からstacked graphの伸長、文明流の脈動、光粒の流入を発生させる

2. **イントロビュー**
   - 冒頭フック後のどこかに、視聴者が「今から何を見るのか」を理解できる説明ビューを入れる
   - 基本はフック直後。ただしコーディング画面を先に見せる構成なら、コーディング後に入れてよい
   - 表示テキスト例:
     - 「上段: Androidが広がった世界」
     - 「下段: その裏で動くAOSP開発文明」
   - 補助表示:
     - `device = 文明圏`
     - `commit = 光粒`
     - `branch = 支流`
     - `release = 巨大同期`

3. **上下同期タイムライン**
   - 上段と下段は同じ時刻で同期して進む
   - 上段で新カテゴリが増える時、下段でも対応するdomainが発光する
   - releaseイベントでは上下両方にパルスを入れる

4. **上段 stacked graph**
   - Smartphone / Tablet / TV / Automotive / Watch / IoT をカテゴリ表示する
   - 普通のビジネスグラフではなく、都市・文明圏・生態系が広がるように描く
   - Android Green を基調にしつつ、カテゴリごとに識別できる色を使う

5. **下段文明流**
   - AOSP 全体を一本の巨大な流れとして表示する
   - repo 名大量表示は禁止
   - branch activity は支流、merge は中央へ吸収される光流にする
   - release前後で明確な状態変化を入れる

6. **HUD**
   - 現在年
   - ecosystemカテゴリ数
   - active domains
   - release pressure
   - development energy
   - 数値は常に動かし、静止画に見せない

7. **CTA**
   - 最後の結果画面に3秒以内で表示する
   - コメントしたくなる問いを1つ入れる
   - 例:
     - 「次はiOS文明を見る？」
     - 「あなたの端末もAndroid？」
     - 「次はどのOS文明？」

### あれば嬉しい機能

- 上段のカテゴリが都市区画のように展開する演出
- 下段の文明流に神経網のような微細な光線を追加
- release前だけ画面全体がわずかに赤く振動する演出
- 終盤に世界中の端末アイコンが緑の光で接続される演出

## 非機能要件

- 対応ブラウザ: Chrome最新版
- レイアウト: 9:16 縦長必須
- 背景: 漆黒 `#000000`
- 重要テキスト: 14px以上、タイトル24px以上
- 重要テキスト・数値はYouTubeショート安全域を考慮し、右端・上端・下端を避ける
- 3秒に1回以上、伸長・発光・吸収・脈動・赤化などの視覚的変化を入れる
- UIは静的な説明画面にせず、常にgraph・文明流・HUDが動いている状態を維持する

## 技術指定

- フロントエンド: HTML / CSS / JavaScript
- 描画: Canvas 2D または SVG + Canvas
- 大量粒子表現が必要なら Canvas 2D または WebGL を使う
- データ量が大きい場合は前処理済みJSONを `src/data/` に配置する
- Docker + nginx で静的配信する
- ポート: Codex は 8887

## データ取得・前処理の想定

候補データ:

- AOSP repository / manifest history
- commit activity by date
- branch / merge / release tag activity
- Android version release timeline
- Android TV / Auto / Wear OS など ecosystem の公開年表

### 下段AOSP解析方針

まずは AOSP のリポジトリを最大1000件程度まで解析して、repo数・branch数・commit密度・merge activity・release tag を集計する。

解析が重すぎる、またはデータ取得が不安定な場合は、以下の順で作戦を変更する。

1. platform系・framework系など主要repoに絞る
2. 年/月単位に集計粒度を落とす
3. AOSP manifest / release tag / 代表repo activity を元にした象徴可視化へ切り替える
4. それでも厳しい場合はデモ用時系列データを生成し、`doc/` に推定・象徴表現であることを明記する

データ取得が難しい場合は、以下の構造を持つデモ用JSONを作成してよい。

- `year`
- `ecosystem`: Smartphone / Tablet / TV / Automotive / Watch / IoT の値
- `domains`: Core OS / Runtime / Native / Media / Automotive / TV / AI/ML の activity
- `releasePressure`
- `developmentEnergy`
- `branchActivity`
- `mergeActivity`

## 想定動画構成

### パターンA: イントロビュー先出し

1. 0-3秒: 「Android はどう世界OSになった？」+ 上下画面の完成ハイライト
2. 3-5秒: イントロビュー「上段=世界への拡張 / 下段=AOSP開発文明」
3. 5-18秒: AIコーディング早送り + プロンプト要約
4. 18-30秒: ecosystem拡張と文明流のrelease圧力を同期再生
5. 30-33秒: CTA「次はどのOS文明？」

### パターンB: コーディング先出し

1. 0-3秒: 「Android はどう世界OSになった？」+ 完成結果の一瞬見せ
2. 3-16秒: AIコーディング早送り + データ整形・上下同期ビュー構築
3. 16-18秒: イントロビュー「device=文明圏 / commit=光粒 / release=巨大同期」
4. 18-30秒: Android文明の拡張と開発流の本編
5. 30-33秒: CTA「あなたの端末もAndroid？」

## テロップ案

- 冒頭: 「Android はどう世界OSになった？」
- 中盤: 「スマホだけでは終わらなかった」
- 終盤: 「世界中のデバイスを支える文明」

## 最終的に視聴者へ与えたい感情

- Android の裏でこんな開発が動いていたのか
- 世界中のデバイスを支えているのか
- 巨大文明みたい
- 人類の共同作業すごい
- 生きている OS みたい

## 避けること

- Git の技術解説
- repo 名大量表示
- commit hash 羅列
- エンジニア向け用語過多
- 毛玉のような graph
- Android ecosystem の成長要因を単純な因果で断定する表現
