デイリーチェック対象サイト（AI業界トレンド・市場シェア・AIツール動向）

コンサル提案資料の根拠用。詳細な数値・引用文例はNotionナレッジベースに蓄積する。

## 取得方法の凡例

- **RSS**: RSS/Atom フィードを取得し、XMLから新着エントリを抽出する
- **WebFetch**: HTMLページを直接取得する
- **WebSearch**: 検索エンジン経由で情報を取得する
- **GoogleNewsRSS**: Google News RSSフィード経由で間接取得する

各ソースの「取得方法」は優先順序を示す。フォールバック条件（403/429時の挙動、リトライ手順など）の詳細は `fetch-flow.md` を参照。

一覧・RSS・Atom から記事へ進むときは、返ってきた href を使う。見出しから URL を組み立てない（B-100採用、2026-12-21）。

RSS URLの記載がないソースはRSS未提供。年次レポートは公開時期前後に重点確認し、それ以外の期間は月1回とする。

---

## 最優先（日次ニュースソース）
### Google News RSS（AI総合）
- RSS URL（英語）: `https://news.google.com/rss/search?q=AI+OR+"artificial+intelligence"+when:1d&hl=en-US&gl=US&ceid=US:en`
- RSS URL（日本語）: `https://news.google.com/rss/search?q=生成AI+OR+LLM+OR+ChatGPT+when:1d&hl=ja&gl=JP&ceid=JP:ja`
- 取得方法: RSS
- 注目点: ブロック中の個別ソース（TechCrunch / The Verge / ITmedia AI+ / テクノエッジ）の記事もアグリゲーション経由で間接取得可能。`site:` 指定で特定メディアに絞ることも可能
- 頻度: 毎日確認
- 備考: 利用規約上は個人的・非商業的利用に限定。ヘッドライン・URL取得の補助として使い、記事要約は元ソースのWebSearch経由で行う

### GIGAZINE
- URL: https://gigazine.net/
- RSS URL（優先）: https://gigazine.net/news/rss_2.0/
- 検索キーワード（WebSearch用）: `GIGAZINE AI 2026`
- 取得方法: RSS → WebSearch
- 注目点: テクノエッジ・ITmedia AI+の代替。AI・ソフトウェア・科学を広くカバー。毎日10〜15記事以上。ボット対策なし
- 頻度: 毎日確認
- 備考: フィード本文は抜粋のみ

### The Decoder
- URL: https://the-decoder.com/
- RSS URL（優先）: https://the-decoder.com/feed/
- 検索キーワード（WebSearch用）: `The Decoder AI news 2026`
- 取得方法: RSS → WebSearch
- 注目点: TechCrunch AI / The Verge AIの代替。AI研究・プロダクト動向が中心。ドイツ発の英語メディア。ボット対策なし
- 頻度: 毎日確認

### VentureBeat AI
- URL: https://venturebeat.com/category/ai/
- RSS URL（優先）: https://venturebeat.com/category/ai/feed/
- 検索キーワード（WebSearch用）: `VentureBeat AI news 2026`
- 取得方法: WebSearch → RSS（B-045採用、2026-10-20）
- 注目点: The Decoderと補完関係。資金調達・M&A・IPO等のディール情報とエンタープライズAI導入事例に強い。フルテキストRSS。1日45〜50記事の高ボリューム
- 頻度: 毎日確認
- 備考: RSS は届くが、2026-10-17 時点で最新項目が 8/27 のまま更新が止まっている。RSS が取れても最新項目が7日以上前なら更新停止とみなし、WebSearch の結果を使う（B-045採用、2026-10-20。対象はこのソースだけ）

### Publickey
- URL: https://www.publickey1.jp/
- RSS URL（優先）: https://www.publickey1.jp/atom.xml
- 検索キーワード（WebSearch用）: `Publickey AI クラウド 2026`
- 取得方法: RSS → WebSearch
- 注目点: エンタープライズIT・クラウド・開発者ツール・LLM関連。M365/Copilot定着化支援等の提案根拠に直結。CloudFlare使用だがRSSエンドポイントは意図的にボット対策から除外
- 頻度: 毎日確認

### Hacker News AI（hnrss.org経由）
- URL: https://news.ycombinator.com/
- RSS URL（優先）: https://hnrss.org/newest?q=AI+OR+LLM&points=50
- 取得方法: RSS
- 注目点: メディアが取り上げる前のツール・プロダクトの速報を捕捉。ポイントフィルタ（50以上）でノイズ除去。RSS/Atom/JSON Feed対応
- 頻度: 毎日確認

### Product Hunt
- URL: https://www.producthunt.com/
- RSS URL（優先）: https://www.producthunt.com/feed
- 検索キーワード（WebSearch用）: `Product Hunt AI tool launch 2026`
- 取得方法: RSS → WebSearch
- 注目点: 新興AIツールのローンチが最も早く集まる場所。AQUAvoice等のトレンドツールはここで初出するケースが多い
- 頻度: 毎日確認
- 備考: WebSearch 経由では個別ツールのローンチ日特定が困難。日付不明時は「今週ローンチ」等の幅をもたせた表現で記載する（B-001採用、2026-06-10）

### GitHub Trending（非公式RSS経由）
- URL: https://github.com/trending
- RSS URL（優先）: https://mshibanami.github.io/GitHubTrendingRSS/daily/python.xml
- RSS URL（補助）: https://mshibanami.github.io/GitHubTrendingRSS/daily/typescript.xml
- 取得方法: RSS
- 注目点: OpenClaw等のトレンドリポジトリを検知。GitHub Actionsで日次生成・GitHub Pagesでホスト。言語別フィードあり
- 頻度: 毎日確認
- 備考: 非公式のコミュニティプロジェクト。サービス停止リスクあり

### MM総研
- URL: https://www.m2ri.jp/
- 検索キーワード（WebSearch用）: `MM総研 生成AI 利用率 2026`
- 取得方法: WebFetch → WebSearch
- 注目点: 国内の生成AIサービス別利用率（ChatGPT/Gemini/Copilot比較）。代替不可。年40件超のプレスリリース（月3〜4件ペース）
- 頻度: 週1回確認
- 備考: 2026-06-07〜06-09 に3日連続「更新なし」のため毎日→週1回に変更（B-003採用、2026-06-10）。速報性不要の調査データであり数日遅れは許容

### 国内エンタープライズ AI 導入事例
- URL（PR TIMES・生成AI キーワード）: https://prtimes.com/topics/keywords/生成AI （B-050採用、2026-12-24。旧 `prtimes.jp` は 301 で転送される）
- URL（クラウド Watch）: https://cloud.watch.impress.co.jp/
- RSS URL（クラウド Watch）: https://cloud.watch.impress.co.jp/data/rss/1.0/clw/feed.rdf
- URL（EnterpriseZine）: https://enterprisezine.jp/
- 検索キーワード（WebSearch用）: `生成AI 導入 工数削減 <当年>` / `生成AI 適用 効果 発表 <当年>`
- 取得方法: RSS（クラウド Watch）→ WebFetch（PR TIMES・EnterpriseZine）→ WebSearch
- 注目点: 国内企業の生成AI・AIエージェント導入のうち、定量成果（工数削減率・開発期間の短縮・ROI）と発表主体・発表日を一次で確かめられるもの
- 頻度: 毎日確認
- 備考: B-036採用（2026-12-13）。`ai-tools.md` は「定量成果を伴うエンタープライズAI導入事例」を最重要の関心に挙げているが、国内事例の定点が無かった（実例: 9/15 のソニー銀行 × 富士通の勘定系開発への適用は、登録ソースのどれからも出なかった）。広域の WebSearch は SEO まとめ記事しか返さず、定点の代わりにならない。
  提案時（9/15）は3ホストともゲートウェイ拒否だったが、2026-12-13 の `curl` ではすべて 200 だった（クラウド Watch の RSS は `application/xml`）。WebFetch での取得は次のセッションで確かめる。
  載せるのは、発表主体と発表日を一次（企業のプレスリリース）で確かめられた事例に限る。数値の無い「導入しました」だけの発表と、まとめ記事のスニペットにしか無い数値は載せない。
  **2026-12-23 に、`prtimes.jp` のトップとキーワードページが 301 で `prtimes.com` へ転送されるのを確かめた**（B-050採用、2026-12-24）。上の備考にある「2026-12-13 の `curl` ではすべて 200」のうち、PR TIMES は旧ホストの記録である。転送先は同じキーワードページで、扱う範囲は変わらない。転送先の `prtimes.com` は 12/23・12/24 のクラウドの巡回ではゲートウェイ拒否だった。kit が 2026-12-24 に `prtimes.com` を許可ドメインへ追加すると決めたので、取得方法欄は WebFetch のままにした。次のセッションで届くかを確かめ、届いたら台帳の該当行に `→ 復旧` を追記する。まだ拒否なら PR TIMES の分は WebSearch で代え、本文を読めなかった事例には「一次未読」と添える。
  転送先のキーワードページが HTML で返すのは最新の10件だけである（続きは「もっと見る」）。2026-12-24 14時台の実測では、その10件は直近1時間ほどの発表だった。個別のプレスリリースは `prtimes.com/main/html/rd/p/…` にある。

### モデル API 料金（主要4社）
- URL（OpenAI）: https://developers.openai.com/api/docs/pricing （B-028採用、2026-10-19）
  - 退役: https://developers.openai.com/api/docs/deprecations （B-028採用、2026-10-19）
- URL（Anthropic）: https://platform.claude.com/docs/en/about-claude/pricing （B-034採用、2026-10-19）
  - 退役期限: https://platform.claude.com/docs/en/about-claude/model-deprecations （B-043採用、2026-10-19）
  - 新モデル・破壊的変更・課金変更: https://platform.claude.com/docs/en/release-notes/overview （B-044採用、2026-10-19）
- URL（Google）: https://aistudio.google.com/docs/pricing （B-048採用、2026-12-13。旧 `ai.google.dev/gemini-api/docs/pricing` は 301 で転送される）
  - 単価・新機能: https://aistudio.google.com/docs/changelog （B-029採用、2026-10-19。URL は B-048採用で差し替え）
  - 廃止期限: https://aistudio.google.com/docs/deprecations （B-041採用、2026-10-19。URL は B-048採用で差し替え）
  - 単価（Vertex AI 側・併用）: https://cloud.google.com/model-garden/pricing （B-048採用、2026-12-13）
- URL（xAI）: https://docs.grok.com/developers/models （B-049採用、2026-12-13。旧 `docs.x.ai/developers/models` は 301 で転送される）
- 検索キーワード（WebSearch用）: `OpenAI API pricing change 2026` / `Anthropic Claude API pricing 2026` / `Gemini API pricing update 2026` / `xAI Grok API pricing 2026` / `LLM API price cut 2026`
- 取得方法: 4社とも WebFetch（一次）→ 失敗時 WebSearch（B-028・B-034採用、2026-10-19。xAI は B-042採用、2026-10-21）
- 注目点: ティア別の入力・出力単価、キャッシュ単価、値下げ/値上げ、モデル退役に伴う単価改定
- 頻度: 毎日確認
- 備考: 2026-08-02 追加（B-009採用）。`ai-tools.md` は「料金・ビジネスモデルの変更」を提案直結の最重要関心に挙げているのに、API 単価の定点ソースが1件も無かった。
  **既存の Business Insider Japan（B-002）は国内向け主要サービスの月次早見表であり、API のティア別単価を告知当日の粒度では追えない。** 2026-08-01 に OpenAI の GPT-5.6 値下げ（Luna 80%減・Terra 20%減、7/30 実施）を1日遅れで二次報道から捕捉した実例がある。
  ⚠️ **2026-08-03 更新: ベンダーごとに到達可否が分かれた。** 実行環境のネットワークポリシーに許可ドメインを追加した結果、`ai.google.dev` が復旧した。
  以下の「ゲートウェイ拒否」と「オリジン403」の定義・判定順序は `fetch-flow.md`「403 を記録する前の判定順序」に集約した（2026-08-06）。本項はその適用例である。
  - **Google（`ai.google.dev`）**: WebFetch で一次取得する（2026-08-03 に `curl` 200 を確認）。Gemini API のティア別単価は一次ページで確定させ、二次スニペットに頼らない。**廃止期限は `deprecations` ページだけを典拠とし**、`changelog` は単価・新機能の確認に使う（B-041採用、2026-10-19）。Google の一次は `ai.google.dev` と `cloud.google.com` に到達でき、`blog.google` と `www.googlecloudpresscorner.com` には到達できない（B-029採用、2026-10-19）
  - **OpenAI（`developers.openai.com`）**: WebFetch で一次取得する。`openai.com` はゲートウェイを抜けた先でサイト側が HTTP 403 を返すが、同じベンダーの別ホストである `developers.openai.com` は読める（B-028採用、2026-10-19）
  - **Anthropic（`platform.claude.com`）**: WebFetch で一次取得する。料金ページはモデル別単価に加えて Batch / Fast mode / データレジデンシー倍率 / プロンプトキャッシュ倍率 / ツール別課金 / Claude Managed Agents の課金を1枚で持つ（B-034採用、2026-10-19）。単価は料金ページとリリースノート、退役期限は廃止ページの2本立てで読む。廃止ページの日付は `Not sooner than`（その日より前には退役しない）の**下限**であり確定した停止日ではないため、確定日は「Deprecation history」節への追加と最低60日前の通知で判定する（B-043採用、2026-10-19）。新モデル・破壊的変更・課金変更の検知はリリースノートを一次とし、`www.anthropic.com/news` の一覧は補助とする（B-044採用、2026-10-19）
  - **xAI（`docs.x.ai`）**: WebFetch で一次取得する。モデル一覧ページがモデルごとの入力・出力単価とコンテキスト長を1枚で持つ（旧 URL `docs.x.ai/docs/models` はここへ転送される）。`x.ai` 本体はオリジン403なので使わない。`docs.x.ai` は 2026-10-19 にゲートウェイ拒否が解消した。GitHub Copilot は xAI モデルを提供元の表示単価で従量課金するため、単価の変化は Copilot の費用にも効く（B-042採用、2026-10-21）

  一次に届かない日の値の裏取りは、複数の二次スニペットの突き合わせと `.last-check-state.md` の旧単価との整合確認で行う（B-028・B-034採用、2026-10-19）。二次情報が割れた場合は `fetch-flow.md` の併記ルールに従う
  リリースノート／changelog は、`.last-check-state.md` に前回記録した最新エントリの日付（その日付を含む）以降を、項目（箇条書き）単位で列挙させ、日付ごとの項目数を前回と突き合わせる。同じ日付の項目数が増えていたら差分として扱う。本文版（`.md`・`.md.txt`）があるページは curl で取って数える。米国の前日午後に載った項目は翌朝の回収になるので、狙いは当日検出ではなく翌日の確実な回収である。廃止期限の確定は deprecations ページで行う（B-041）（B-031採用、2026-10-20。旧 B-030 の料金・廃止ページの全節列挙は見送り）
  **2026-11-03 に Google の3ページが `aistudio.google.com/docs/` 配下へ 301 で移った**（B-048採用、2026-12-13）。上の備考にある「Google（`ai.google.dev`）」「2026-08-03 に `curl` 200 を確認」は旧ホストの記録である。転送先は 2026-12-12 まで許可ドメイン外で、単価と廃止日の一次確認が40日止まっていた。2026-12-13 に `aistudio.google.com` を許可ドメインに追加し、`curl` で3ページとも 200 / `text/markdown` を確かめた。転送先は Markdown をそのまま返すので `curl` で取り、changelog は `## ` の日付見出しごとに項目数を数える。**WebFetch での取得は次のセッションで確かめる。** 届かなければ `fetch-flow.md` どおり切り分ける。**採用後の最初のセッションは、11/3 以降の changelog と廃止ページを読み直す。**
  Vertex AI 側の料金ページは `cloud.google.com/vertex-ai/generative-ai/pricing` から 301 を2回経て `cloud.google.com/model-garden/pricing` へ移っている（2026-12-13 `curl` 200）。aistudio が読めない日の単価の代替一次に使う。Gemini API と Vertex AI は単価が一致しないことがあるので、どちらの値かを書く。
  **2026-12-01 に xAI のモデル一覧が `docs.grok.com` へ 301 で移った**（B-049採用、2026-12-13）。上の備考にある「xAI（`docs.x.ai`）」「2026-10-19 にゲートウェイ拒否が解消した」は旧ホストの記録である。2026-12-13 に `docs.grok.com` を許可ドメインに追加し、`curl` 200 を確かめた。WebFetch での取得は次のセッションで確かめる。

### Google Cloud ブログ（AI・機械学習）
- URL: https://cloud.google.com/blog/products/ai-machine-learning/
- 取得方法: WebFetch → WebSearch
- 注目点: Gemini Enterprise の課金方式・コミット割引率・支出上限とクォータ・オフピーク割引
- 頻度: 週1回確認
- 備考: 2026-10-19 追加（B-029採用、B-038 を統合）。一覧には公開日が出ないため、料金に関わる記事は一覧の href から個別 URL を取って WebFetch し、公開日を確定させる

## 高優先（四半期・月次データソース）

### IDC / IDC Japan
- URL（グローバル）: https://www.idc.com
- URL（国内）: https://www.idc.com/jp
- 検索キーワード（WebSearch用）: `IDC AI market forecast 2026` / `IDC Japan AI市場予測 2026`
- 取得方法: WebFetch → WebSearch
- 注目点: グローバル・国内AI市場規模予測の基準値。主要数値は無料
- 頻度: 毎日確認
- 備考: 四半期〜半年でプレスリリース公開。公開時期が不定のため日次チェックを維持

### Similarweb AI Tracker
- URL: https://www.similarweb.com/top-websites/ai-chatbots-and-tools/
- 取得先（発信元の月次投稿）: https://x.com/Similarweb （「Gen AI website traffic share update」の投稿）（B-035採用、2026-10-19）
- 検索キーワード（WebSearch用）: `Similarweb AI tools traffic share 2026` / `Similarweb "Gen AI website traffic share update" <対象月> <年>`
- 取得方法: WebSearch（発信元投稿を検索面のタイトルで読む）→ 到達できれば WebFetch（B-035採用、2026-10-19）
- 注目点: AIツールサイトの月間訪問数・トラフィックシェア。a16zレポートのデータ提供元。トップレベル指標は無料
- 頻度: 毎日確認
- 備考: 月次更新だが公開時期が不定のため日次チェックを維持。投稿タイトルに当月値と過去比較（12カ月前・6カ月前・3カ月前）が全文で載るため、本文へ到達できなくても数値を確定できる。投稿ごとに公表月が異なるため、必ず投稿単位で対象月を確認する（B-035採用、2026-10-19）

### Business Insider Japan（AIサービス料金早見表）
- URL: https://www.businessinsider.jp/
- 検索キーワード（WebSearch用）: `Business Insider Japan AI サービス 料金 早見表 2026`
- 取得方法: WebSearch
- 注目点: 主要 AI サービスの料金・プラン変更の月次早見表。コンサル提案の料金根拠に直結
- 頻度: 月1回確認（月初〜中旬の更新を想定）
- 備考: 2026年6月版を初活用し有用と確認（B-002採用、2026-06-10）

### NRC デイリートラッキング
- URL: https://www.nrc.co.jp/
- 検索キーワード（WebSearch用）: `NRC 生成AI デイリートラッキング 2026`
- 取得方法: WebSearch
- 注目点: 2022年5月から生成AI利用経験率を日次蓄積。サービス別利用率の時系列推移を四半期レポートで無料公開。提案書で推移グラフを直接引用可
- 頻度: 週1回。四半期レポート公開時（1月・4月・7月・10月頃）は重点確認

### TLDR AI（週次スイープ）
- URL: https://tldr.tech/ai
- URL（号別）: `https://tldr.tech/ai/YYYY-MM-DD`（平日発行。例: https://tldr.tech/ai/2026-12-11 ）
- 取得方法: curl（号別 URL を直近7日分）→ 失敗時 WebSearch（B-047採用、2026-12-13）
- 注目点: 92万人購読の日刊AIニュースレター。取りこぼし検知に有用
- 頻度: 週1回。直近7日分の見出しを通読し、`.last-check-state.md` に未収録の項目を catch-up 収録する（B-008採用、2026-10-19）
- 備考: WebSearch では号が引けない週が続いた（10/27・12/7 など）。号別ページは `curl` で 200（約8〜9万バイト）が返り、`<h3>` 見出しを抜き出せば足りる。土日と米国の祝日は号が無く 404 になるので、障害として記録しない。収録するときは見出しの元記事（一次）を確かめる（B-047採用、2026-12-13）

### 主要クラウド4社の IR 決算ページ
- URL（Microsoft）: https://www.microsoft.com/en-us/investor/earnings/default
- URL（Alphabet）: https://abc.xyz/investor/
- URL（Amazon）: https://ir.aboutamazon.com/quarterly-results/default.aspx
- URL（Meta）: https://investor.atmeta.com/
- 検索キーワード（WebSearch用）: `<社名> <四半期> <年> earnings results cloud revenue capex` / `Nvidia <四半期> results data center revenue`
- 取得方法: WebFetch（IR 一次）→ WebSearch。Nvidia・Apple・SEC の提出書類は WebSearch
- 注目点: クラウド事業の売上と成長率（Azure / Google Cloud / AWS）、AI 関連の売上と利用者数（M365 Copilot の有料シート数など）、設備投資の実績と見通し
- 頻度: 1月・4月・7月・10月の決算発表週は毎日確認。それ以外の時期は確認しない
- 備考: B-007採用（2026-12-13）。定点が無いため、決算日を WebSearch で拾ってから都度 IR ページを探していた。
  2026-12-13 実測（`curl`）: Microsoft は 200。Alphabet・Amazon・Meta は HTTP 403（オリジン403）。`curl` の 403 は WebFetch の可否を代表しないので、まず WebFetch を試す（10/31 は `ir.aboutamazon.com` に WebFetch で届いた）。届かなければ WebSearch で2系統以上の一致を取り、`fetch-flow.md` の併記ルールに従う。
  `investor.nvidia.com`・`nvidianews.nvidia.com`・`www.sec.gov`・`www.globenewswire.com` は許可ドメイン外（ゲートウェイ拒否）で、復旧チェックの対象にしない。
  決算日は各社が数週間前に告知する。決算月の初めに4社の発表日を WebSearch で確かめ、`.last-check-state.md` に残す。

### JDLA（日本ディープラーニング協会）
- URL（ニュース一覧）: https://www.jdla.org/news/
- RSS URL: https://www.jdla.org/feed/
- URL（C認証）: https://www.jdla.org/ai-governance/certification/
- 検索キーワード（WebSearch用）: `JDLA C認証 AIガバナンス 2026` / `日本ディープラーニング協会 認証 2026`
- 取得方法: RSS → WebFetch → WebSearch
- 注目点: AI ガバナンス認証（C認証）の取得企業と制度改定、G検定・E資格の変更、ガイドラインと提言の公開
- 頻度: 週1回確認
- 備考: B-023採用（2026-12-13）。未登録だったため、8/4 運用開始の C認証を6日遅れで捕捉した。国内の制度・認証系の定点は、ほかに総務省 情報通信白書（年次）しか無い。
  提案時（8/10）は `www.jdla.org` がゲートウェイ拒否だったが、2026-12-13 の `curl` ではニュース一覧・C認証ページ・RSS（`application/rss+xml`）とも 200 だった。WebFetch での取得は次のセッションで確かめる。
  試験の日程やイベントの告知は載せない。制度・認証・ガイドラインに限る。

### サービス廃止・移行告知（クラウド・モデルベンダー）
- URL（AWS・Bedrock のモデルライフサイクル）: https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html
- URL（AWS・発表）: https://aws.amazon.com/blogs/aws/ （RSS: https://aws.amazon.com/blogs/aws/feed/ ）
- URL（Microsoft・Foundry のモデル退役）: https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements
- URL（Google Cloud・Vertex AI の廃止）: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations
- URL（OpenAI・ヘルプセンター）: https://help.openai.com/ （退役・移行の FAQ。例: https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq ）
- 検索キーワード（WebSearch用）: `<ベンダー> service retirement migration announcement <月> 2026` / `Amazon Bedrock maintenance mode end of support 2026` / `ChatGPT feature retirement FAQ 2026`
- 取得方法: WebFetch → WebSearch
- 注目点: サービスと機能の提供終了、新規受付の停止（maintenance mode）、移行先と移行期限
- 頻度: 週1回確認
- 備考: B-024採用（2026-12-13）。この種の告知はプレスリリースではなくドキュメントの改訂として出るので、ニュースの見出しにならない（実例: 7/30 の Bedrock Agents Classic の maintenance mode 移行を12日遅れ、12/11 のカスタム GPT 退役を当日に捕捉した）。
  モデル API の退役期限（OpenAI・Anthropic・Gemini）は「モデル API 料金（主要4社）」項の退役ページで毎日見ている。本項はサービスと機能の側を見る。
  2026-12-13 実測（`curl`）: 上の URL はすべて 200。提案時（8/11）は `docs.aws.amazon.com` がゲートウェイ拒否だったが、現在は届く。旧 `cloud.google.com/vertex-ai/generative-ai/docs/deprecations` は 301 で `docs.cloud.google.com` へ、旧 `learn.microsoft.com/en-us/azure/ai-foundry/…` は 301 で `/azure/foundry/…` へ転送される。
  Learn のページは `<meta name="updated_at">` が動いた週だけ本文を読む。OpenAI のヘルプセンターは一覧が無いので、WebSearch（`site:help.openai.com retirement`）で新しい FAQ を探す。
  見つけた期限は `output-style.md`「今後の期限と再確認」の節に入れる。

### AI 開発ツールのセキュリティ開示
- URL（Anthropic・協調開示の公開台帳）: https://red.anthropic.com/2026/cvd/ （年が変わったらパスの年を改める）
- URL（Anthropic・Trust Center）: https://trust.anthropic.com/
- URL（検証ベンダー）: https://www.hacktron.ai/blog ・ https://www.air.security/
- 検索キーワード（WebSearch用）: `Claude Code OR Codex OR Copilot vulnerability disclosure <月> 2026` / `AI coding agent security advisory CVE <月> 2026` / `MCP server supply chain attack <月> 2026` / `<推論基盤ベンダー> security incident <月> 2026`
- 取得方法: WebFetch（上の URL）→ WebSearch（2系統以上の一致で構成する）
- 注目点: コーディングエージェントとエージェント連携基盤（MCP・スキル・プラグイン）の脆弱性と侵害、CVE 番号、修正版、連携済みアカウントや設定ファイル経由の情報露出、推論委託先の侵害
- 頻度: 週1回確認
- 備考: B-040採用（2026-12-13）。`ai-tools.md` は「組織に導入できるかどうか（セキュリティ）」を関心に挙げているのに、セキュリティの定点が1件も無かった。登録ソース外の検索や GIGAZINE 経由で、5〜19日遅れの捕捉が続いていた。
  2026-12-13 実測（`curl`）: 上の URL は 200（`hacktron.ai` は 307 で `www.hacktron.ai` へ転送される。`www.hacktron.ai` は同日に許可ドメインへ追加した）。
  `github.com/<org>/<repo>/security/advisories` と `github.com/advisories` は `curl` では 403 だが、`github.com` は WebFetch で読めることがある。まず WebFetch を試す。
  `www.vulncheck.com`・`apiiro.com`・`orca.security` は許可ドメイン外（ゲートウェイ拒否）なので、WebSearch で読む。
  載せるのは、製品名・影響範囲・修正状況を一次か2系統以上の二次で確かめられたものに限る。更新タグは `[セキュリティ]` を付ける。

## 年次レポート（公開時期に合わせて確認）

⚠️ **公開想定月は「毎日確認」とする**（B-010採用、2026-08-02）。年次レポートは公開が単日に集中するため、週1回の確認では最大6日の遅延が構造的に生じる。実例: 2026-07-24 公表の令和8年版 情報通信白書を 08-02 まで**9日間**捕捉できなかった（企業の生成AI業務利用 86.4%〈前年度 55.2%〉・個人の利用経験 58.8%〈同 26.7%〉・業務変革で「組織的な取組はない」が日本 27.0% 対 米国 1.4% という、提案の前提数値を直接置き換える内容だった）。**取りこぼしの原因は登録漏れではなく頻度設定にある。**

### McKinsey State of AI
- URL: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai
- 検索キーワード（WebSearch用）: `McKinsey State of AI survey 2026`
- 取得方法: WebSearch
- 注目点: 企業AI導入率、AIエージェント浸透度。完全無料。経営層への訴求力が高い
- 頻度: 年次公開（春頃）。**3〜5月は毎日確認**（公開月が「春頃」としか特定できないため、想定期間すべてを毎日確認とする。B-010採用、2026-08-02）

### Stanford HAI AI Index
- URL: https://hai.stanford.edu/ai-index
- 検索キーワード（WebSearch用）: `Stanford HAI AI Index Report 2026`
- 取得方法: WebSearch
- 注目点: 市場全体感の概観。完全無料。投資動向・技術進化・導入率・政策を1レポートで網羅
- 頻度: 年次公開（4月）。**4月は毎日確認**、3月・5月は週1回（B-010採用、2026-08-02）

### 総務省 情報通信白書
- URL: https://www.soumu.go.jp/johotsusintokei/whitepaper/
- 検索キーワード（WebSearch用）: `総務省 情報通信白書 AI 2026`
- 取得方法: WebSearch
- 注目点: 日本のAI利用率の国際比較（日米独中4カ国）。完全無料。Excel/CSVデータあり
- 頻度: 年次公開（7月）。**7月は毎日確認**、6月・8月は週1回（B-010採用、2026-08-02）

### a16z Top 100 Gen AI Consumer Apps
- URL: https://a16z.com/100-gen-ai-apps/
- 検索キーワード（WebSearch用）: `a16z top 100 gen AI consumer apps 2026`
- 取得方法: WebSearch
- 注目点: Similarweb＋Sensor Towerデータに基づくAIアプリランキング（Web Top50＋モバイルTop50）。完全無料
- 頻度: 半年更新。**1月・7月は毎日確認**（B-010採用、2026-08-02）

### Gartner Magic Quadrant
- URL: https://www.gartner.com
- 検索キーワード（WebSearch用）: `Gartner Magic Quadrant AI 2026`
- 取得方法: WebSearch
- 注目点: ベンダー選定の権威。有料だがLeaderベンダー経由で主要MQ入手可
- 頻度: 年次（カテゴリ別に順次公開）

## 必要時に参照

### 旧日次ソース（ブロック中 — Google News RSS `site:` 指定で間接カバー）

- **TechCrunch AI** (`techcrunch.com`): GoogleNewsRSS URL `https://news.google.com/rss/search?q=site:techcrunch.com+AI&hl=en-US&gl=US&ceid=US:en`
- **The Verge AI** (`theverge.com`): GoogleNewsRSS URL `https://news.google.com/rss/search?q=site:theverge.com+AI&hl=en-US&gl=US&ceid=US:en`
- **ITmedia AI＋** (`itmedia.co.jp`): GoogleNewsRSS URL `https://news.google.com/rss/search?q=site:itmedia.co.jp+AI&hl=ja&gl=JP&ceid=JP:ja` / RSS URL（要テスト）`https://rss.itmedia.co.jp/rss/2.0/aiplus.xml`
- **テクノエッジ** (`techno-edge.net`): GoogleNewsRSS URL `https://news.google.com/rss/search?q=site:techno-edge.net&hl=ja&gl=JP&ceid=JP:ja`

### 市場データ・調査レポート

- **Synergy Research Group** (`srgresearch.com`): クラウドシェア（AWS/Azure/GCP）データが必要な場合
- **ITR Market View** (`itr.co.jp`): 国内AIベンダー別シェアが必要な場合
- **富士キメラ総研** (`fcr.co.jp`): AI市場の4層構造分解が必要な場合
- **Sensor Tower** (`sensortower.com`): モバイルAIアプリDL数・課金額が必要な場合
- **PwC Japan 生成AI実態調査** (`pwc.com/jp/`): 日本と海外の導入格差を5カ国比較で示したい場合

### ニュースメディア・ニュースレター

- **Ledge.ai** (`ledge.ai`): 国内最大級AI特化メディア。RSS: `ledge.ai/feed/`
- **Import AI** (`importai.substack.com`): Anthropic共同創業者の一人Jack Clark著の週刊AI動向。RSS: `importai.substack.com/feed`
- **ASCII.jp** (`ascii.jp`): AI専用セクションあり。RSS: `https://ascii.jp/rss.xml`

### 開発者コミュニティ・ベンチマーク

- **Stack Overflow Developer Survey** (`survey.stackoverflow.co`): LLM・フレームワーク別の利用率比較が必要な場合
- **LMSYS Chatbot Arena** (`arena.ai/leaderboard`): LLMモデル間の性能比較データが必要な場合
- **Zenn AIトピック** (`zenn.dev/topics/ai`): 日本語開発者コミュニティの実装情報。RSS: `https://zenn.dev/topics/ai/feed`
