# REAL POOL SIMULATOR — 0.3.22-preview

14-1で得点後も古いブレイク球指定が残り、成立する攻撃を拒否していた問題を修正。停止配置から次の計画を組み直します。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.22-preview.html>

中核7種目48打を確認。問題配置8打5得点、再ラック直後4球連取、終盤は再ラックをまたぐ6球連取。8ボールは8打の合法勝利、カイルンは6打2点。全種目の競技品質・iPhone・販売品質は未完成です。

[修正・検証・次の欠陥](STRAIGHT_PHASE_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md) / [公開記録](PUBLICATION_HISTORY.json)

# REAL POOL SIMULATOR — 0.3.21-preview

AIの有限復旧を小分けに計算し、思考中の種目・台条件変更と遅延エラーを扱います。14-1の保存局面は発射待ち約39→12秒。球が動く途中結果の誤合格も防止しました。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.21-preview.html>

中核7種目42打を確認。固定条件で8ボール8打の合法勝利、14-1で9球連取、カイルン6打2点。ただし別の14-1配置は守備応酬が残り、取り切り性能向上の認定ではありません。全種目・iPhone・販売品質は未完成です。

[修正・成功と失敗・検証範囲](RECOVERY_RESPONSIVENESS_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md) / [公開記録](PUBLICATION_HISTORY.json)

# REAL POOL SIMULATOR — 0.3.20-preview

狙い・速度・撞点などを変更した後に古い入球結果を再利用する欠陥を修正。中核7種目30打を実走し、未発射・接触限界超過0。14-1の守備応酬、同期処理の操作待ち、全競技品質・実機は未達。販売完成ではありません。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.20-preview.html>

詳細：CERTIFICATE_INPUT_AUDIT.md、DEVELOPMENT_LEDGER.md、PUBLICATION_HISTORY.json。

# REAL POOL SIMULATOR — 0.3.19-preview

AIが撞点限界を超えた入力でショットしていた不一致を修正。全7種目の最終監査で実行不能な候補を拒否し、14-1の継続ブレイクは限界内の新しい候補を物理計算します。予測用の乱数も分離。得点を保証する修正ではなく、実行できる一打だけで競うための修正です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.19-preview.html>

[原因・訂正・実走・未達](CONTACT_CONTRACT_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.18-preview

AIの実行直前の説明で、1回の計算成功を成功率100%と見せる表現を修正。試行条件数と未確認の許容幅を示し、比較指数を勝率と区別します。入力が変われば以前の試行記録を表示に流用しません。継続ブレイクで接触限界を超える入力の予測実行不一致を追加発見し、修正中です。詳細画面、競技品質と実機も未完成です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.18-preview.html>

[修正・検証・未達](DECISION_READOUT_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.17-preview

14-1の復旧時に大規模探索で停止する経路を修正。計算していない試行回数の補填と、未発射時の架空の減点・手番交代を除去しました。保存終盤12打で11球連取、別の旧停止配置で4打の進行を確認。多条件での競技品質・説明・実機は未完成です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.17-preview.html>

[修正・失敗案・検証・未達](PRECISION_RECOVERY_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.16-preview

14-1の再ラック後、復旧探索の終了通知が失われAI思考中のままになる不具合を修正。神設定の保存終盤配置で再ラックを跨ぐ8球連取を確認。思考時間・誤差耐性・全種目と実機は未完成です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.16-preview.html>

[修正・検証・未達](RECOVERY_DELIVERY_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.15-preview

速度＋／−ボタンの無反応とキーボード操作を修正。14-1のショット説明を実際の選択と照合し、役割球を入れるのに「残す」と案内する矛盾を除去しました。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.15-preview.html>

[修正と未達](CONTROL_ADVICE_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.14-preview

テンボール・プッシュアウトの旧選択が新試合へ割り込む不具合と二重実行を修正。プリセット・履歴・課題解答・助言の速度をkm/hへ統一。物理入力と保存値は維持しています。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.14-preview.html>

公開確認で速度＋／−ボタンの未接続も発見。次の修正対象です。

[根拠と未達](OPTION_SPEED_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.13-preview

カイルンの別ルート探索を改善。理論値で15打連続成功・5点連取、保存8配置の8成功を確認しました。14-1の古いブレイク選択が種目切替後の台を書き換える不具合も修正。難所の約10秒待ち、誤差ありAI、全種目と実機の品質は未完成です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.13-preview.html>

[修正・実走・失敗案・未達](KAIRUN_ALTERNATIVE_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.12-preview

カイルンの候補生成中も種目切替を処理できるよう修正。検証環境では段階5の切替要求の遅延を約1秒から24ms以内へ短縮しました。同じ保存8配置の7成功を維持し、理論値6打で2点連取。誤差ありAI、残り1配置、全種目・iPhone・販売品質は未完成です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.12-preview.html>

[修正・失敗した試行・検証結果](KAIRUN_RESPONSIVENESS_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.11-preview

カイルンの神・理論値AIの候補順を改善。同じ保存8配置の実走比較で得点4→7、以前の4成功を維持しました。接触順・段階・落球復帰に合わせて助言表示も修正。残り1配置、長い連続得点、誤差耐性、全種目の競技品質は未完成です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.11-preview.html>

[改善・途中案・失敗・検証条件](KAIRUN_EXPANSION_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.10-preview

カイルンで、得点できる候補を調べる前に探索時間を使い切る問題を修正。配置から作る候補と、球が動く間の先読みを改善しました。同じ検証環境の保存8配置では得点0→4。残り4配置、撞き誤差への耐性、長い連続得点は未完成です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.10-preview.html>

[修正・実行結果・未達](KAIRUN_SEARCH_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.9-preview

先読みが「停止した球」の微小な速度・回転を次打へ持ち越す不一致を修正。本番の停止処理と揃え、カイルンの偽の次段階成功を除去。７種目×３条件・２打ずつで二つの計算経路の停止位置と接触履歴が一致しました。AI全ゲームや実機の合格ではありません。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.9-preview.html>

[今回の根拠と未採用案](STOPPED_STATE_AUDIT.md) / [開発台帳](DEVELOPMENT_LEDGER.md)

# REAL POOL SIMULATOR — 0.3.8-preview

カイルン初球でチョーク限界外の撞点を成功候補にしていた問題を修正。配置から別の実行可能な候補を探索します。限界内の理論値6打で2点連取。world設定の精度誤差への耐性は未完成です。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.8-preview.html>

**訂正：下記0.3.7の12打4点には限界外撞点の初球が含まれ、現実的な取り切りの証明には使いません。観測履歴として残します。**

# REAL POOL SIMULATOR — 0.3.7-preview

カイルンの5段階で候補生成が除外されていた欠陥を修正。同じ初期配置・台条件、理論値ストロークで12打連続段階成功・4点連取。保存失敗配置の7条件でも得点を確認。競技完成や実機評価を意味しません。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.7-preview.html>

# REAL POOL SIMULATOR — 0.3.6-preview

2D互換表示も使える領域に合わせて台を縦置きし、狙いのタップ位置と目標円を同期。390×844で台の長辺はフリー約1.58倍、対戦約1.36倍（旧表示計算比）。iPhone実機は未検証。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.6-preview.html>

# REAL POOL SIMULATOR — 0.3.5-preview

停止目標をプレイ中の盤面にも表示。練習入口でメニューを閉じ、練習終了と記録保持を追加。新しい設定画面に旧スクロール禁止が及ぶ問題を修正。実機・全種目完成・販売品質は未達。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.5-preview.html>

# REAL POOL SIMULATOR — 0.3.4-preview

9・10ボールの手球停止位置を反復練習。目標円・誤差cm・同じ配置への復元・最大50打保存を追加。スクラッチを成功扱いしない実走回帰を確認。台・用具設定の保存、全種目学習、実機評価、販売品質は未完成。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.4-preview.html>

# REAL POOL SIMULATOR — 0.3.3-preview

[開発台帳](DEVELOPMENT_LEDGER.md) / [要望管理](REQUIREMENTS.json)

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.3-preview.html>

盤面外のパネルが台の表示領域を縮める誤判定を修正。対戦中の縦横・画面高さ変化・メニュー開閉を2D/WebGLで回帰検証。iPhone実機は未確認。その他の販売未達は開発台帳に保持。

## 以前の記録

開発再開時は [DEVELOPMENT_LEDGER.md](DEVELOPMENT_LEDGER.md) を最初に読み、[REQUIREMENTS.json](REQUIREMENTS.json) の要望と証拠を更新してください。公開ビルドで台帳整合性を検査します。

# REAL POOL SIMULATOR — 0.3.2-preview

2026-12-10。実ショット解析の見やすさと構えの表示を改善。

入口：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.2-preview.html>

- 真上と横からの視点を切替。横視点は球の高さを記録から表示する2D投影で、奥行きは省略。
- 手球・最初の的球の速度、回転数、球底面の台からの高さを15pxの独立した表示欄へ。速度は3軸の合成速度。
- 構え図の接触位置にキュー角度と左右・上下の撞点を反映。高い角度でもキューを表示域内に収める。
- 記録のない解析操作を無効化。コマ送りやモード切替後の再生ボタン状態を修正。
- 盤面の復帰、縦横切替、実ショット記録とライブ停止位置の一致、ゲーム配置を変更しない再生を再検証。

ブリッジは依然として説明表示で、手の接触やキュー支持の物理モデルは未実装。全画面UI刷新、全種目競技品質、実機検証は未完了です。

## 過去の記録

# REAL POOL SIMULATOR — 0.3.1-preview

正式名称は未決定。知人店舗「POOL LABO」との混同を避けるため、製品名・画面・アクセシビリティ表記からLABO／ラボを除去。コード識別子と保存キー、過去の公開URLは互換性のため保持します。

開発版：<https://littlepond-t.github.io/pool-simulator-labo/REAL_POOL_SIMULATOR_0.3.1-preview.html>

0.3の操作・実ショット解析・FUJIYAMA復帰処理の確認を継承。販売品質への作業は継続中で、完成版ではありません。未達事項は PRODUCT_READINESS.md を参照。

## 過去の開発記録（当時の名称）

# LABO 0.3.0-preview — 操作と実ショット解析

2026-12-09。販売品質を目指す開発版。販売可能な完成版ではありません。

入口：<https://littlepond-t.github.io/pool-simulator-labo/BILLIARDS_LABO_0.3.0-preview.html>

メニューの「狙い・構え・実ショットを拡大」から使用。追加種目では「スロー解析」を選びます。

- 画面領域の復帰、キュー後方での方向操作、イメージボール拡大と0.01度調整。
- km/h表示、キュー角度の側面表示、ブリッジ位置の説明表示。
- 実ショットの1/600秒記録を最大16倍・1/50速度で観察。接触点・手球・的球へ注目できます。
- 再生中は対戦の配置や得点を変更しません。インパクト前はキュー動作モデルです。

検証結果と未達項目は `PRODUCT_READINESS.md` と `STUDY_VALIDATION.json` に記載。iPhone実機、全種目の競技品質、販売用iOSビルドは未完了。元版・通常公開版・0.2プレビューを保持しています。

ビルド：`python tools/patch_base.py` → `python tools/export_release.py ../release-0.3-preview`。

FUJIYAMA：自球へ先当てして無効ポケットのみなら、相手が初期ポイントを選んで手番交代。公式／大阪の両プリセットで配置選択から交代まで回帰確認。復帰ボタンの「継続」を「確定」に訂正。規則全体の完全適合を保証するものではありません。

## 0.2の記録

# LABO 0.2.0-preview — 追加種目の開発版

2026-12-09。0.1.0を保全した追加実装。完成版・競技認証版ではありません。

開発版の入口：<https://littlepond-t.github.io/pool-simulator-labo/BILLIARDS_LABO_0.2.0-preview.html>

メニュー内の「種目・練習・学ぶ」または上部の「LABO」から選択します。通常の公開URL（index.html）は0.1.0を維持します。

- ワンポケット、チャイニーズエイト（Heyball）、フリーピラミッド、スヌーカーの交互操作・反復練習テーブル。
- 種目ごとに台寸法、球径・質量、口幅を分離。元の1/600秒物理コアから独立インスタンスを生成し、既存種目の物理状態を変更しません。
- 新しい「遊ぶ・練習・学ぶ・設定」の入口、全11種目のルール要点と判断のヒント、3つの練習配置。
- 追加テーブルは縦横に合わせて回転・最大表示。操作は台の外。2DとWebGL 3Dの表示を用意。

## 未完了のため公開時に区別すべき事項

追加4種目の専用AI・全審判裁定・大会運用、台の実測校正、iPhone実機/Safari試験は未完了。Heyballの曲面ジョーは近似形状、PyramidはFBSR旧設備仕様を参照したモデルです。既存全画面のiOS風への全面刷新、JPA/JCLの完全なリーグ運用、世界最高水準AIの保証、実力向上の効果測定も未完了です。画像・動画機能は今回変更していません。

## ビルドと検証

```
python tools/patch_base.py
python tools/build_discipline_engine.py
node tests/core.test.cjs
node tests/disciplines.test.cjs
python tests/disciplines_browser.py
python tools/export_release.py ../release-0.2-preview
```

追加モードの細部で未対応：密着球の事前宣告と審判裁量、Heyballの同時接触時の組選択・ブレイク強度警告／時間制限・シュートアウト、Pyramidの全接触伝達裁定。通常ファール・基本得点の試験と、競技ルール全体の完全適合を混同しないでください。新モードのショット軌道は実物理計算ですが、現在の狙い線は幾何学的な方向表示であり、衝突後の完全予測ではありません。

## 次段階の製品方針（2026-12-09追加）

各種目が安定した後、台・球・ルールを独立選択できるカスタム練習を検討する。公式競技プリセットと区別し、口より大きい球、球数不足、配置の台外逸脱などの成立条件を検査する。現在は種目別プロファイルを分離する基盤までで、混成モードのUI・ルール互換処理は未実装。

完成段階でアプリタイトルを再考し、ストア販売を目指す。名称・価格・課金方式・ネイティブアプリ化・ストア登録は未決定。購入価値を判断できる競技品質、継続練習の有用性、実機操作性を先に検証する。

スヌーカーは赤15個・カラー指定・交互得点・カラー再配置・順取り・基本罰点・リスポットブラックの試験実装。フリーボール、Foul and a Miss、密着球などは未対応で、公式対戦の完全再現ではない。

## 元版と0.1.0の記録

# REAL POOL SIMULATOR — LABO 0.1.0

2026-12-08公開 / 小池 崇氏の要望に基づく派生開発の第1段階。

**元の公開版は変更していません。** ベースは v8.85.1、コミット `7f5e4b63ea1e19fa1d78cb8b7d310beb56fd808c`。過去の v8.54 系とは区別してください。元リポジトリのREADMEはv8.68.0表記でしたが、実ソースでv8.85.1を確認しています。

- 元の公開版：<https://littlepond-t.github.io/pool-simulator-/>
- 元のソース：<https://github.com/littlepond-t/pool-simulator->
- 派生版：<https://littlepond-t.github.io/pool-simulator-labo/>
- 派生版リポジトリ：<https://github.com/littlepond-t/pool-simulator-labo>（2026-12-08公開）。
- ベースの識別情報：`BASELINE.json`。ローカルタグ `baseline-v8.85.1`、派生ブランチ `labo/0.1.0`。

## 今回使えるもの

| 要望 | この版の対応 |
| --- | --- |
| 起動時に昔の色が見える | 初期描画を専用の暗色起動画面で覆い、盤面描画後に表示。代替描画のラシャ色も選択色に合わせる。起動エラー時の回復画面は残す |
| JPA / JCL モード | **9ボールの個人得点練習・試作**。JPAは球別得点とSL別目標。JCLは勝者14点・敗者の合法入球数、両者ヒル、交互ブレイク、400未満を含む場合の3ファール例外。完全な公式リーグモードではない |
| サービスエースを初期設定で無効 | 9ボールで初期OFF。合法ブレイクの9番は実際にスポットへ戻し、撞いた側が続行。設定でONに戻せる。ブレイク後の配置予測にも反映 |
| 写真から配置再現 | 端末の写真選択／撮影入口、四隅指定、遠近補正、球位置候補、番号の手動確認、位置修正、練習盤面への反映 |
| 動画から配置再現 | 動画を開く、時刻指定、フレームを取り込む。各時刻の番号・位置を確認して配置記録を作る |
| 動画を3D再生 | **確認した配置記録の直線補間表示**。自動追跡・接触時刻・回転・撞点・人体動作の復元ではない |
| 動画からレベルを数値化 | 未実装。実測データ、難度補正、比較基準が必要。根拠のない総合点や公式レーティングを表示しない |
| プレイ／観戦のキュー動作 | テイクバック、ポーズ、加速、フォロースルー。実行したキュースピード、手球初速、撞点を別表示。球運動は元の物理計算を利用。選手の全身姿勢再現ではない |

元の7種目、TRICK、赤・黄ボール選択などは保持しています。今回、それら全体の競技的完成度を証明したわけではありません。世界トップ水準のAI完成を宣言するリリースでもありません。

## 使い方

1. **メニュー → 写真・動画 LABO** を開きます。球が動いている間は停止後に開いてください。
2. 写真または動画を選びます。動画は停止し、時刻へ移動して「このフレームを取り込む」を押します。
3. 台の長辺が横になる向きにし、クッション鼻先の内側四隅を左上→右上→右下→左下の順に指定します。
4. 「球位置の候補を検出」を押し、球番号を指定します。見落としは追加、誤検出は削除、位置はドラッグまたは数値で修正します。
5. 種目と必要条件を選び、「この配置で新しく練習する」を押します。試合の得点やファール履歴は復元しません。

番号未設定、重複、手球なし、重なり、台外の配置は取り込めません。9ft（2.54×1.27m）を前提とします。球の高さ、強い遠近、照明、似た色、密集、手やキューによる遮蔽で誤差が出ます。番号の自動認識はありません。

動画は「この時刻を記録」で保存し、2時刻以上あれば補間再生できます。記録点間の距離から算出する値は、実軌道長やショット初速ではありません。

配置は端末内保存またはJSON書き出しで保持できます。メディアはこの機能からサーバーに送信しません。画像・動画本体は配置JSONには含めません。カメラ起動やHEIC/HEVC対応はブラウザに依存し、iPhone実機では未確認です。

## JPA / JCL の範囲

**9ボールの得点練習**に限ります。8ボール、団体戦、公式スキル計算、チーム制限、持ち時間、タイムアウト、スコア提出は未実装。元のAIはこれらの得点期待値に最適化されていません。エースOFFは公式標準と異なるカスタム設定として明示しています。

JCLは公式資料を参照しました。

- <https://csi-pool.jp/9ball-rule.pdf>
- <https://csi-pool.jp/player-handbook.pdf>

JPAは公式ページ・資料の本文取得に失敗したため、競技解説で照合した暫定仕様です。**細則の最終公式照合は未完了**で、製品内にも表示しています。

- 公式入口：<https://www.poolplayers.jp/rules/>
- 暫定照合に使用：<https://www.billiards-cues.jp/rule/jpa/>

## 実装構成と保存領域

GitHub公開ルートの `index.html` は、必要な追加コードを内包した単体HTMLです。開発用の分割ソース、テスト、再生成手順、検証記録は `BILLIARDS_LABO_0.1.0_source.zip` に収録しています。以下はZIPを展開した開発用構成です。初回転送用の `labo-source.zip` はベースHTMLを含まない小容量の変更ソースであり、完全な開発用パッケージには上記のZIPを使用してください。

- `index.html`：元のHTMLへ限定した接続部分を追加。物理ソルバーの衝突・摩擦は今回変更していません。
- `lab/core.js`：設定、遠近変換、配置検証、球候補、キュー動作。
- `lab/bridge.js`：既存の物理・描画・ルールとの接続。生成時にHTML内部へ挿入。
- `lab/ui.js` / `lab/ui.css`：取り込み、編集、保存、配置記録再生。
- `lab/league.js`：得点練習の判定と表示。
- `tools/patch_base.py`：ベースSHAから再生成する差分適用手順。
- `tools/export_release.py`：単体HTMLと配布ZIPの作成。

GitHub Pagesでリポジトリを分けても保存領域は同じオリジンです。そのため元アプリ由来の設定も `pool-labo-base-v1:` で分離しました。元の版の設定・学習記録を上書きしません。独自設定は `pool-labo-settings-v1`、配置は `pool-labo-layout-v1` です。

## 検証と限界

実行結果は `VALIDATION.json`、`MEDIA_AI_VALIDATION.json`、`RELEASE_VALIDATION.json` に保存します。テスト数は競技的完成度を意味しません。

- 遠近変換の往復、交差した四隅と不正配置の拒否。
- 合成画像の候補検出。実写の識別精度を測ったものではありません。
- 指定速度に対するインパクト時キュー速度、実ショット、種目変更による予約破棄。
- エースON/OFF、予測側の9番スポット、リーグ得点処理。
- 390×844と844×390での取り込み画面の収まり、WebGL起動。
- 合成MP4から0秒と0.8秒の配置取り込み、AI探索から発射までの接続、二重発射防止。
- 全7種目を各1打、実物理で停止・判定まで進行。全試合の検証ではありません。
- 単体HTMLのネットワーク依存なし起動、得点表示と盤面の分離。

**iPhone実機・Safariは未検証**です。全ラック完走、勝率、連続得点、トップ選手水準の攻守判断は、この派生機能の確認では評価していません。動画からの撞点推定・自動技量判定は次段階の研究対象です。

## 再実行

元のベースコミットが取得済みなら `python tools/patch_base.py` で再生成できます。GitHubから再生成する場合は、まず開発用ZIPを展開し、Gitリポジトリ内で `git fetch https://github.com/littlepond-t/pool-simulator-.git 7f5e4b63ea1e19fa1d78cb8b7d310beb56fd808c` で固定したベースを取得してください。配布ZIPからはそのまま `index.html` と `lab/` を使用できます。

```bash
node tests/core.test.cjs
BILLIARDS_BROWSER=/path/to/chromium python tests/browser.py
BILLIARDS_BROWSER=/path/to/chromium python tests/media_ai.py
python tools/export_release.py /absolute/output/directory
```

Pythonの検証にはPlaywright、Pillow、ffmpegが必要です。テストは自身でHTTPサーバーを起動します。ブラウザのパスは環境に合わせて指定してください。

公開更新は元リポジトリへpushせず、派生先のみに登録します。ローカルの `upstream` のpush先は事故防止のため `DISABLED` にしています。

produced by littlepond
