# データノート — 由来と表現の範囲

## 結論（最重要・上下とも実データ）

本作は **上段・下段とも実データ** の 2 層構成。

- **上段（アクティブ Android 端末数）＝ 実数（REAL）**: Google 公式発表のアクティブ/アクティベーション端末数（10 億=2013、20 億=2017、30 億=2021 など）を年次の実数カーブとして描画。`index.html` の `ACTIVE_DEVICES`（単位＝十億台）に格納。
- **下段（AOSP 開発文明）＝ 実データ（REAL）**: 実 AOSP リポジトリの **manifest と git 履歴を解析した実測値**。`scripts/build_aosp_data.py`（manifest）＋ `scripts/build_aosp_activity.py`（git）で生成し `src/data/aosp-real.json` に格納。

### 上段（アクティブ端末数）の実データと出典

| 年 | 値 | 種別 | 出典（Google 公式） |
|---|---|---|---|
| 2011 | 1 億 | activated | Google I/O 2011 |
| 2012 | 5 億 | activated | 2012-09 公式 |
| 2013 | 10 億 | activated | 2013-09 公式 |
| 2014 | 10 億 | 30 日アクティブ(MAU) | Google I/O 2014（指標が活性化→MAU へ） |
| 2015 | 14 億 | active | 2015-09 公式 |
| 2017 | 20 億 | active(MAU) | Google I/O 2017 |
| 2019 | 25 億 | active | Google I/O 2019 |
| 2021 | 30 億 | active | 2021-05 公式 |

- **マイルストーン年は公式発表の実数**。**マイルストーン間の年は線形補間**（2010/2016/2018/2020 等）。
- **2021 以降は公式の新しい数字が無い**ため 30 億で保持（横ばい＝データ欠落ではなく未発表）。
- 2013→2014 で指標が「累計アクティベーション」→「30 日アクティブ(MAU)」に変わった点に注意（どちらも 10 億規模で連続）。
- **端末種別（スマホ/TV/車…）の内訳は持たない**（統一された公開実数が無いため、合計のアクティブ端末数のみを実数表示）。グラフ上の白点は公式発表年のマーカー。

### 下段で「実」なもの

| 項目 | 実データの内容 | 取得元 |
|---|---|---|
| repos カウンタ | 各 Android リリースの manifest の **実 project 数**（2011:221 … 2024:1425, main:1045） | `android.googlesource.com/platform/manifest` 各リリースブランチ |
| カテゴリ別 repo 数・分類 | 実 manifest の path を規則ベースで 14 レーンに集約した**実カウント** | 同上 |
| 各帯の太さ（その年の規模） | 代表 repo の**年次実コミット数**（`^0.78` 圧縮） | 下記 git 解析 |
| **白い折れ線**（contributor/年） | 全カテゴリの**年次実 contributor 数（authors）合計**の時系列 | git 解析 |
| 各帯の登場年（源流位置） | 代表 repo の**実初コミット年** | git 解析 |
| contributors カウンタ | 全帯の**年次実 authors 合計**（信頼最終年で保持） | git 解析（`%an` ユニーク数/年） |
| commits（累積）カウンタ | 全帯の**実コミット累積数**（例 約 209 万） | git 解析 |

代表 repo（aosp の各サブシステム 1 本ずつ、`--filter=tree:0` treeless clone で全履歴解析）:
Core OS=system/core, Native=bionic, Runtime/ART=art, Framework=frameworks/base,
Graphics=frameworks/native, Media=frameworks/av, Connectivity=packages/modules/Connectivity,
Apps=packages/apps/Settings, Security=system/security, Kernel/HAL=hardware/interfaces,
Build=build, TV=packages/apps/TV, Automotive=packages/services/Car, AI/ML=packages/modules/NeuralNetworks。

### 下段で「実だが注意」なもの

- **代表 repo は各カテゴリの代理**。1000+ 全 repo を 1 本ずつ解析したのではなく、サブシステム 1 本で代表させた**実測値**。背景の repo ダスト＋repos カウンタで全体規模を示す。
- **Wear / IoT(Things)** は AOSP platform manifest に代表 repo が無く、レーンから除外（`structuralOnly`）。上段の Watch/IoT は ecosystem（端末）としては存在するが、AOSP 開発系統としては別管理という実情を反映。
- **2024–2025 はミラー遅延の部分データ**（2024: authors 3,481 は健全だが commits 104k は約4割／2025: authors 672・commits 6k はほぼ未集計／2026: データ無し）。データ自体は取得済み（`meta.fetchedAt` 2026-06-02）で、**直近年が途中までしか入っていない**だけ。
- **2本の信頼最終年を分離**（自動検出, `≥ 年次最大の50%`）:
    - **commit 系（河の太さ）= `gReliableYear`（現データで 2023）**。2024 の commit は部分的なので 2023 を保持し、右端での偽の窄まりを防ぐ。
    - **author 系（contributor 折れ線）= `gReliableAuthorYear`（現データで 2024）**。author 数は年初に飽和するため部分年でもほぼ実数で、2024 まで実測を描画。
- **contributor 折れ線**: `gReliableAuthorYear` までは**実線（実測）**、それ以降の年は**点線＋淡色（保持）**で描き、先端ラベルに「（〜2024 実測）」と明示（フラットなのはデータ欠落ではなく部分年の保持であることを示す）。
- **HUD の commits（累積）は全実測年を加算**（部分年も実コミットなので加算は嘘でなく単調増加）。
- **release の縦閃光は整数年境界の演出**で、史実のリリース日厳密値ではない。

### 上段の軸ラベル（横軸＝年・縦軸＝アクティブ端末数）

- **横軸**: 2008–2026 固定の年軸（下段と同一 `xOf`）。到達年＝明るい／未到達＝淡色。
- **縦軸**: アクティブ端末数（**実数**、0 / 10 億 / 20 億 / 30 億）。キャプションは「アクティブ端末数」。
- **先端ポイントの数値**: リーディングエッジに現在のアクティブ端末数（例 30 億台）を「アクティブ端末（実数）」ラベル付きで表示。グラフ上の白点は公式発表年（実数）のマーカー。

> ~~旧仕様: 上段は Smartphone/Tablet/TV/… の「相対存在感指数（0–100 象徴値）」の積み上げ~~ → ユーザー要望で **Google 公式のアクティブ端末数（実数）** に置き換え。端末種別の内訳は持たない（統一実数が無いため合計のみ）。

## 何が「実データ由来」か

| 項目 | 実事実に基づく点 | 出典の性質 |
|---|---|---|
| 年表の骨格（2008–2026） | Android 各メジャーバージョンの公開年 | Android 公開リリース履歴 |
| Smartphone の立ち上がり（2008–） | Android 1.0 / G1 以降 | 公開年表 |
| Tablet（2011–） | Honeycomb (3.0) のタブレット向け投入 | 公開年表 |
| TV / Automotive / Watch（2014–） | Android TV・Android Auto・Android Wear の発表年 | 公開年表 |
| IoT（2015–） | Brillo / Android Things | 公開年表 |
| Runtime の段差（2014） | Dalvik → ART 既定化（Lollipop） | 公開年表 |
| AAOS（2017–）/ AI・ML（2017–、2023 以降に急増） | Android Automotive OS、NNAPI/ML Kit、on-device AI（Gemini Nano 等） | 公開年表 |

## 何が「補間・保持」か（上段）

- アクティブ端末数のうち**公式発表年以外（マイルストーン間）は線形補間**。**2021 以降は公式の新数字が無く 30 億で保持**（横ばいはデータ欠落ではない）。
- ~~旧 `ecosystem[]`（Smartphone/Tablet/… の 0–100 象徴値）~~ は不使用（データ定義はコードに残るが描画しない）。

## なぜ「代表 repo」方式にしたか（設計判断）

- AOSP は 1000+ repo（実測：main で 1045）からなり、全 repo を 1 本ずつ全履歴解析するのは過大。
- そこで **各サブシステム 1 本の代表 repo を treeless（`--filter=tree:0`）で全履歴クローン**し実測。1 本あたり数秒〜・数十 MB（frameworks/base のみ約 400MB）で、計 ~1 分・~0.9GB で 14 レーン分の実データが得られた。
- 個々の repo を全部描くと毛玉になるため、**代表 1 本＝カテゴリの実測代理**としつつ、全体規模は repos カウンタ＋背景ダストで示す。
- ~~全 repo を象徴値で塗る~~ → ユーザー要望により**下段は実 git 解析へ移行**（旧象徴版は `index.html` の `domains[]` 経由のフォールバックとして残置）。

## 視聴者への明示

- 下段は **実 AOSP git 解析の大河（Streamgraph）**（repos/contributors/commits は実測値）。
- 上段は **Google 公式発表のアクティブ端末数（実数）**。マイルストーン間は補間、2021 以降は未発表のため 30 億で保持。

## 再生成・更新方法

```bash
cd android-civilization-flow
python3 scripts/build_aosp_data.py        # 実 manifest -> repo数/カテゴリ/inception
python3 scripts/build_aosp_activity.py    # 代表repo treeless clone -> 年次 commit/merge/author
# どちらも src/data/aosp-real.json を更新（data_raw/ にクローンをキャッシュ、再実行は差分のみ）
```

- 上段: `src/data/android-timeline.json` の `frames[]`（＋ `index.html` の `FALLBACK_DATA`）。
- `aosp-real.json` が読めない場合、下段は `domains[]` ベースの象徴フォールバックで描画する。
