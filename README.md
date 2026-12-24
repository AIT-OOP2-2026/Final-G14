# 教科書バトン

## 1. アプリケーション概要

**教科書バトン**は、大学生同士で教科書や参考書を無料で譲り合うためのWebアプリケーションです。

使い終わった教材を必要としている学生へ引き継ぐことで、学生の経済的負担を軽減し、教材の有効活用を目指します。

### コンセプト

「使い終わった教科書を、次に必要とする学生へ。」

## 2. 主な機能

### 教科書・参考書の出品
- 教科書・参考書の登録、編集、削除
- 書籍名、著者名、使用した授業名などの登録
- 教科書の写真の登録
- 使用期間・使用頻度の表示
- 傷や汚れ、書き込みなどの状態表示
- 受け渡し可能な曜日・時間帯・場所の登録

### 教科書検索
- 教科書一覧の表示
- 教科書名・著者名・授業名による検索
- 教科書の詳細情報の確認
- 譲渡申請

### リクエスト掲示板
- 欲しい教科書の募集投稿
- リクエストへのコメント
- コメントを通じた譲渡相談
- リクエストの解決済み管理

### 譲渡申請・取引管理
- 先着順による譲渡申請
- 申請状況の管理
- 受け渡し日時・場所の調整
- 譲渡完了の管理
- 申請キャンセル後の再募集

### ユーザー管理
- ユーザー登録（登録は自由）
- ログイン・ログアウト
- マイページ
- 自分の出品・リクエスト・取引履歴の確認

## 3. ステータス管理

画面に表示する日本語と、プログラム内部で使用する英語の値を統一します。

### 教科書出品（Textbook.status）

| 内部値 | 画面表示 | 説明 |
|---|---|---|
| `available` | 募集中 | 譲渡相手を募集している |
| `pending` | 申請済み | 有効な譲渡申請が入っている |
| `completed` | 譲渡済み | 受け渡しが完了している |

### リクエスト（Request.status）

| 内部値 | 画面表示 | 説明 |
|---|---|---|
| `open` | リクエスト受付中 | 教科書を探している |
| `resolved` | 解決済み | 必要な教科書が見つかった |

### 譲渡申請（Application.status）

| 内部値 | 画面表示 | 説明 |
|---|---|---|
| `pending` | 申請中 | 申請が有効で、受け渡し前 |
| `cancelled` | キャンセル | 申請者が申請を取り消した |
| `completed` | 完了 | 受け渡しが完了した |

### 教科書の外観状態（Textbook.condition）

| 内部値 | 画面表示 |
|---|---|
| `S` | 新品に近い |
| `A` | 目立った傷・汚れなし |
| `B` | 少し傷・汚れあり |
| `C` | 書き込み・傷・汚れあり |

外観状態と使用状況は別々に管理します。`has_writing` は書き込みの有無を表す真偽値です。

## 4. 使用技術

| 技術・ライブラリ | 用途 |
|---|---|
| Python | アプリケーションの処理 |
| Flask | Webアプリケーションフレームワーク |
| HTML | 画面構造 |
| CSS | 画面デザイン |
| JavaScript | 動的な画面操作 |
| SQLite | データベース |
| Peewee | ORM・データベース操作 |
| Flask-Login | ユーザー認証・ログイン状態管理 |
| Flask-WTF | フォーム処理・入力検証 |
| Pillow | 画像処理 |
| Bootstrap | デザイン補助（CDN利用を想定） |

BootstrapはCDNを利用するため、通常はPythonパッケージとしてインストールする必要はありません。

## 5. 開発環境の構築

### 仮想環境の作成

```bash
python -m venv venv
```

### 仮想環境の有効化

Mac / Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### ライブラリのインストール

プロジェクトのルートディレクトリで実行します。

```bash
pip install -r requirements.txt
```

`requirements.txt` がまだ作成されていない場合は、次のコマンドで基本ライブラリをインストールできます。

```bash
pip install Flask peewee Flask-Login Flask-WTF Pillow
```

### アプリケーションの起動

```bash
python app.py
```

起動後、ターミナルに表示されたローカルURLにブラウザでアクセスします。

## 6. ディレクトリ構成

以下をプロジェクトの標準構成とします。実装の進行に合わせてファイルを追加する場合は、AGENT.mdのルールに従います。

```text
textbook-baton/
├── app.py
├── config.py
├── db.py
├── models.py
├── requirements.txt
├── README.md
├── AGENT.md
│
├── blueprints/
│   ├── __init__.py
│   ├── auth.py
│   ├── textbook.py
│   ├── application.py
│   ├── request.py
│   └── mypage.py
│
├── services/
│   ├── __init__.py
│   ├── textbook_service.py
│   ├── application_service.py
│   └── request_service.py
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── auth/
│   │   ├── login.html
│   │   └── register.html
│   ├── textbook/
│   │   ├── list.html
│   │   ├── detail.html
│   │   ├── create.html
│   │   └── edit.html
│   ├── application/
│   │   ├── list.html
│   │   └── detail.html
│   ├── request/
│   │   ├── list.html
│   │   ├── detail.html
│   │   └── create.html
│   └── mypage/
│       └── index.html
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── auth.css
│   │   ├── textbook.css
│   │   ├── application.css
│   │   └── request.css
│   ├── js/
│   │   ├── main.js
│   │   ├── auth.js
│   │   ├── textbook.js
│   │   ├── application.js
│   │   └── request.js
│   └── images/
│
├── uploads/
│
└── instance/
    └── textbook_baton.db
```

### 主なファイル・ディレクトリの役割

| ファイル・ディレクトリ | 役割 |
|---|---|
| `app.py` | Flaskアプリケーションの生成・Blueprint登録・起動 |
| `config.py` | アプリケーション設定 |
| `db.py` | SQLiteデータベース接続 |
| `models.py` | Peeweeによるデータベースモデルとステータス定数 |
| `blueprints/` | URL・画面遷移・リクエスト受付の処理 |
| `services/` | 検索・申請・ステータス更新などの業務処理 |
| `templates/` | Jinja2を使用したHTML画面 |
| `static/` | 共通・機能別CSS／JavaScript・静的画像 |
| `uploads/` | ユーザーが登録した教科書画像 |
| `instance/` | SQLiteデータベースなどの実行時データ |

## 7. データベース設計

データベースには、以下の5つのモデルを使用します。クラス名・フィールド名は全員で統一し、独自の別名を作らないでください。

### 7.1 User（ユーザー）

| フィールド名 | 内容 |
|---|---|
| `user_id` | ユーザーID |
| `username` | ユーザー名 |
| `email` | メールアドレス |
| `password_hash` | ハッシュ化されたパスワード |
| `university` | 大学名 |
| `department` | 学部・学科 |
| `grade` | 学年 |
| `created_at` | 登録日時 |

### 7.2 Textbook（教科書・参考書）

| フィールド名 | 内容 |
|---|---|
| `textbook_id` | 教科書ID |
| `user` | 出品者（Userへの外部キー） |
| `title` | 教科書名 |
| `author` | 著者名 |
| `subject_name` | 使用した授業名 |
| `image_path` | 画像ファイルの保存先 |
| `usage_period` | 使用期間 |
| `usage_frequency` | 使用頻度 |
| `condition` | 外観状態（S・A・B・C） |
| `has_writing` | 書き込みの有無 |
| `description` | 説明・補足 |
| `available_days` | 受け渡し可能な曜日・日付 |
| `available_time` | 受け渡し可能な時間帯 |
| `handover_location` | 受け渡し場所 |
| `status` | 出品ステータス |
| `created_at` | 出品日時 |

### 7.3 Request（リクエスト）

| フィールド名 | 内容 |
|---|---|
| `request_id` | リクエストID |
| `user` | 投稿者（Userへの外部キー） |
| `title` | 欲しい教科書名 |
| `subject_name` | 授業名 |
| `author` | 著者名 |
| `publisher` | 出版社 |
| `desired_condition` | 希望する状態 |
| `description` | 詳細・コメント |
| `status` | リクエストステータス |
| `created_at` | 投稿日時 |

### 7.4 Comment（コメント）

| フィールド名 | 内容 |
|---|---|
| `comment_id` | コメントID |
| `request` | 対象リクエスト（Requestへの外部キー） |
| `user` | コメント投稿者（Userへの外部キー） |
| `content` | コメント内容 |
| `created_at` | 投稿日時 |

### 7.5 Application（譲渡申請）

| フィールド名 | 内容 |
|---|---|
| `application_id` | 申請ID |
| `textbook` | 対象教科書（Textbookへの外部キー） |
| `applicant` | 申請者（Userへの外部キー） |
| `status` | 申請ステータス |
| `created_at` | 申請日時 |
| `completed_at` | 取引完了日時 |

## 8. 命名規則

プロジェクト全体で以下の命名規則を統一します。

| 対象 | 命名規則 | 例 |
|---|---|---|
| Python変数 | `snake_case` | `textbook_id` |
| Python関数 | `snake_case` | `get_textbook_list()` |
| Pythonクラス | `PascalCase` | `Textbook` |
| 定数 | `UPPER_SNAKE_CASE` | `TEXTBOOK_AVAILABLE` |
| HTMLファイル | `snake_case` | `textbook_list.html` |
| CSSクラス | `kebab-case` | `textbook-card` |
| JavaScript変数 | `camelCase` | `textbookId` |
| DBフィールド | `snake_case` | `created_at` |

教科書名を表すフィールドは、必ず `title` を使用します。`book_name` や `textbook_name` などの別名は使用しません。

## 9. 利用上のルール

- 教科書・参考書の譲渡は無料とする。
- 基本的に大学内で直接手渡しする。
- 譲渡申請は先着順とする。
- 教科書の状態や使用状況を正確に登録する。
- 出品者が設定した受け渡し条件を確認して取引する。
- 申請がキャンセルされた場合は、教科書を再募集できるようにする。

## 10. 4人での開発体制

| 担当 | 主な担当ファイル・機能 |
|---|---|
| A | `blueprints/auth.py`、`blueprints/mypage.py`、`static/css/auth.css`、`static/js/auth.js`：ユーザー登録・ログイン・マイページ |
| B | `blueprints/textbook.py`、`services/textbook_service.py`、`static/css/textbook.css`、`static/js/textbook.js`：教科書出品・編集・削除 |
| C | `blueprints/application.py`、`services/application_service.py`、`static/css/application.css`、`static/js/application.js`：教科書検索・詳細・譲渡申請 |
| D | `blueprints/request.py`、`services/request_service.py`、`static/css/request.css`、`static/js/request.js`：リクエスト掲示板・コメント |

`app.py`、`config.py`、`db.py`、`models.py`、`templates/base.html` は共通ファイルです。変更する場合は事前にメンバー間で共有してください。

共同開発の詳細なルールは `AGENT.md` を参照してください。
