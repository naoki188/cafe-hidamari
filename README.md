# 喫茶ひだまり — サンプルホームページ

カフェ・飲食店向けの1ページ構成サイトです。店舗情報、メニュー、ギャラリー、問い合わせフォームを含みます。

## ファイル構成

- `index.html` — ページ本体
- `styles.css` — デザイン（配色・レイアウト）
- `script.js` — ナビ開閉・メニュータブ切り替え・問い合わせフォームの簡易動作
- `tests/test_site.py` — 依存なしで動く簡易スモークテスト

## 見る・動かす

このフォルダで下記を実行すると、ブラウザで確認できます。

```bash
cd cafe-hidamari
python3 -m http.server 8000
```

`http://localhost:8000` を開いてください。`index.html` を直接ダブルクリックして開いても基本的には動作します。

## テスト

追加の依存なしで実行できる簡易スモークテストを用意しています。アンカーリンクの整合性や
`id` の重複、参照しているCSS/JSファイルの存在などをチェックします。

```bash
python3 tests/test_site.py
```

## カスタマイズのポイント

- **店名・文言**: `index.html` 内の「喫茶ひだまり」「メニュー」「住所」などのテキストを実際の内容に置き換えてください。
- **配色**: `styles.css` 冒頭の `:root { --color-accent: ... }` を変更すると、サイト全体のテーマカラーが変わります。
- **写真**: `#gallery` セクションの `.gallery-item` は現在CSSグラデーションの仮素材です。実際の写真を使う場合は、
  ```html
  <div class="gallery-item" style="background-image:url('images/xxx.jpg')"><span>店内の様子</span></div>
  ```
  のように `background-image` を指定するか、`<img>` タグに差し替えてください。
- **地図**: `#access` セクションの地図はOpenStreetMapの仮の座標です。実際の住所の座標に `bbox` パラメータを差し替えてください（Googleマップの埋め込みiframeに変更しても構いません）。
- **問い合わせフォーム**: 現在はデモ動作（実際には送信されません）です。実際に送信できるようにするには、
  [Formspree](https://formspree.io/) や [Getform](https://getform.io/) などのフォーム送信サービスに登録し、`<form>` タグの `action` に発行されたURLを設定してください（`method="POST"` も追加してください）。

## 公開する

完成したら、GitHub Pages・Netlify・Vercelなどの静的サイトホスティングにこのフォルダをアップロードすると公開できます。
