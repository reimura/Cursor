# Cursor 日本語化手順

## 手順1: 日本語言語パック拡張機能のインストール

1. Cursorを開きます
2. 左サイドバーの「拡張機能」アイコン（四角が4つ並んでいるアイコン）をクリック
3. 検索ボックスに「Japanese Language Pack」と入力
4. 「Japanese Language Pack for Visual Studio Code」（Microsoft製）を探します
5. 「インストール」ボタンをクリック
6. インストール後、Cursorを再起動します

## 手順2: 言語設定の確認

`locale.json`ファイルは既に作成済みです。以下の場所にあります：
- `C:\Users\rmuramat\AppData\Roaming\Cursor\User\locale.json`

内容：
```json
{
  "locale": "ja"
}
```

## 手順3: Cursorの再起動

拡張機能をインストールした後、Cursorを完全に閉じて再度起動してください。

## 注意事項

- 拡張機能のインストール時にSSL証明書エラーが発生する場合は、企業のプロキシ設定を確認してください
- 言語パックがインストールされていない場合、`locale.json`だけでは日本語化されません
- 一部のメニューやメッセージが英語のままの場合もあります

## トラブルシューティング

もし日本語化されない場合：

1. **拡張機能の確認**
   - `Ctrl+Shift+X` で拡張機能パネルを開く
   - 「Japanese Language Pack」がインストールされているか確認

2. **手動で言語を変更**
   - `Ctrl+Shift+P` でコマンドパレットを開く
   - 「Configure Display Language」と入力
   - 「Japanese」を選択

3. **設定ファイルの確認**
   - `settings.json`に以下を追加：
   ```json
   {
     "locale": "ja"
   }
   ```






