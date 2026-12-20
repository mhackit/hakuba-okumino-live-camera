# 白馬・奥美濃ライブカメラ

道路ライブカメラの最新画像を1ページにまとめた静的サイト（GitHub Pages 想定）。

- `hakuba/` 白馬ライブカメラ（長野県大町建設事務所 12台）
- `okumino/` 奥美濃ライブカメラ（岐阜県 道の情報 13台・国交省 岐阜国道事務所 7台）
- `index.html` 2エリアへの入口

## 編集方法

カメラやリンクは `areas.json` を編集して `python3 build.py` を実行すると
`hakuba/index.html` と `okumino/index.html` が再生成されます（見た目・動作は `template.html`）。
canonical URL を入れる場合は `python3 build.py https://<user>.github.io/<repo>` のように公開URLを渡します。

カメラの書き方（`areas.json`）:

- `"rp": N` … 大町建設事務所のカメラ N 番（`rpNNNb.jpg`）。配信元が HTTP のみのため images.weserv.nl 経由で表示
- `"mlit": "ID", "anchor": "r156-1"` … 岐阜国道事務所のカメラ画像 ID と一覧ページのアンカー
- `"gifu": "0011"` … 岐阜県 道の情報（郡上土木）のカメラ `douro_050_0011.jpg`
- 任意の画像は `"img": "https://...", "sourceUrl": "https://..."`（HTTP のみなら `"proxy": true`）

## 公開URL

- https://mhackit.github.io/hakuba-okumino-live-camera/
- 白馬: https://mhackit.github.io/hakuba-okumino-live-camera/hakuba/
- 奥美濃: https://mhackit.github.io/hakuba-okumino-live-camera/okumino/
