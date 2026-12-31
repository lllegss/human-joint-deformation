# Human Joint Deformation

**[標準版をダウンロード（Python不要）](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-skill.zip)** · [スキル本文](skills/human-joint-deformation/SKILL.md) · [English](README.en.md) · [MIT](LICENSE)

3D人体モデルの関節を曲げたとき、自然な折れ込みと修正が必要な変形を見分けるためのAIスキルです。肩、肘、手首、手指、股関節、膝、足首、首や背骨などに使えます。

**標準版は `SKILL.md` と `LICENSE` の2ファイルだけです。** 画像を読めるAIにスキル本文とポーズの画像を渡せば、特定の3Dソフトやスクリプトを使わずに比較できます。

| 状態 | 注目する点 |
|---|---|
| 基本姿勢 | 意図した接触か、元からある貫通か、編集で生じた貫通か。 |
| 動作中 | 内側の肉が寄り、外側の厚みを保ったまま、伸ばすと滑らかに戻るか。 |
| 面の変形 | 交差の有無にかかわらず、一枚の面がつぶれたり、ねじれたりしていないか。 |

たとえば、深く曲げた肘の内側に隠れる重なりは残せます。曲げる途中の一瞬だけ外側が尖る場合は、その前後を細かく動かし、同じ面を追います。

## 使い方

標準版のZIPを展開し、使う環境に合わせて渡します。

- **画像を使って相談する場合**　[SKILL.md](skills/human-joint-deformation/SKILL.md) を添付するか、本文を貼り付けます。基本姿勢・曲げる途中・深く曲げた姿勢・戻りの画像を同じ視点でそろえると、同じ箇所を追えます。
- **[Agent Skills](https://agentskills.io/specification) 対応のAI**　展開した `human-joint-deformation` フォルダをスキルの保存先に置きます。Codex で全プロジェクトに使う場合は `$CODEX_HOME/skills/`、未設定なら `~/.codex/skills/` です。

### 依頼例

> $human-joint-deformation しゃがむ途中で股下が片側に引かれます。基本姿勢から戻りまで比較し、残していい接触と直すべき変形を分けてください。今回は調査だけで、モデルは変更しないでください。

> $human-joint-deformation 腕を上げたときの肩先のくぼみを改善してください。原本と顔を保護し、まず補正を足さず、鎖骨・肩甲骨・上腕の連動を確認してください。

リグを直接動かしたり、モデルを編集したりするには、AIがそのモデルを操作できる環境が必要です。

### v0.1.0 からの更新

旧版に上書きすると古いスクリプトが残ります。手元の変更を確認し、旧フォルダをスキル保存先の外に退避してから、標準版を置いてください。

## 計測ツール（オプション）

[計測ツールをダウンロード](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-measurements.zip) · [計測ガイドと使用例](measurements/README.md)

数値で確認したい場合に、標準版とは別の場所に展開します。

- Python 3.9 以降の標準ライブラリで、面のつぶれ、四角面の折り返し候補、骨への追従のずれを調べられます。
- Blender 用の読み取り専用スクリプトで、変形後の座標や三角形同士の交差候補を取得できます。

GitHub の「Code → Download ZIP」と「Source code」には計測ツールも含まれます。標準版だけを使う場合は、冒頭のリンクから入手してください。

## ライセンス

本文と付属コードは [MIT ライセンス](LICENSE) です。人体モデル、リグ、制作データは含みません。
