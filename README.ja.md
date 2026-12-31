# Human Joint Deformation

**[日本語版をダウンロード（Python不要）](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-skill-ja.zip)** · [日本語のスキル本文](skills/human-joint-deformation/SKILL.ja.md) · [English](README.md) · [英語版をダウンロード](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-skill.zip)

3D人体モデルの関節を曲げたとき、自然な折れ込みと修正が必要な変形を見分けるためのAIスキルです。肩、肘、手首、手指、股関節、膝、足首、首や背骨などに使えます。

**英語版も日本語版も `SKILL.md` と `LICENSE` の2ファイルだけです。** 画像を読めるAIにスキル本文とポーズの画像を渡せば、特定の3Dソフトやスクリプトを使わずに比較できます。

| 状態 | 注目する点 |
|---|---|
| 基本姿勢 | 意図した接触か、元からある貫通か、編集で生じた貫通か。 |
| 動作中 | 内側の肉が寄り、外側の厚みを保ったまま、伸ばすと滑らかに戻るか。 |
| 面の変形 | 交差の有無にかかわらず、一枚の面がつぶれたり、ねじれたりしていないか。 |

たとえば、深く曲げた肘の内側に隠れる重なりは残せます。曲げる途中の一瞬だけ外側が尖る場合は、その前後を細かく動かし、同じ面を追います。

## 使い方

英語が標準です。日本語で使う場合は、このページの先頭にある日本語版のZIPを選んでください。

- **画像を使って相談する場合**　日本語版の `SKILL.md` を添付するか、[日本語の本文](skills/human-joint-deformation/SKILL.ja.md)を貼り付けます。基本姿勢・曲げる途中・深く曲げた姿勢・戻りの画像を同じ視点でそろえると、同じ箇所を追えます。
- **[Agent Skills](https://agentskills.io/specification) 対応のAI**　展開した `human-joint-deformation` フォルダをスキルの保存先に置きます。Codex で全プロジェクトに使う場合は `$CODEX_HOME/skills/`、未設定なら `~/.codex/skills/` です。

### 依頼例

> $human-joint-deformation しゃがむ途中で股下が片側に引かれます。基本姿勢から戻りまで比較し、残していい接触と直すべき変形を分けてください。今回は調査だけで、モデルは変更しないでください。

> $human-joint-deformation 腕を上げたときの肩先のくぼみを改善してください。原本と顔を保護し、まず補正を足さず、鎖骨・肩甲骨・上腕の連動を確認してください。

> $human-joint-deformation 一括操作と個別の曲げを重ねたときだけ足の小指がつぶれます。関節制限の有無で、実際の角度と指腹の厚みを空中と接地で比較してください。

リグを直接動かしたり、モデルを編集したりするには、AIがそのモデルを操作できる環境が必要です。

### 言語の切り替えと旧版からの更新

両言語でスキル名とフォルダ名は共通です。言語を切り替える場合は手元の変更を確認し、旧フォルダをスキル保存先の外に退避してから、使いたい言語のフォルダを置いてください。v0.1.0 から更新する場合もこの手順で古いスクリプトが残るのを防げます。

## 計測ツール（オプション）

[計測ツールをダウンロード](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-measurements.zip) · [日本語の計測ガイドと使用例](measurements/README.ja.md) · [English guide](measurements/README.md)

数値で確認したい場合に、スキルとは別の場所に展開します。計測ツールのZIPには日英両方のガイドが入っています。

- Python 3.9 以降の標準ライブラリで、面のつぶれ、四角面の折り返し候補、骨への追従のずれを調べられます。
- Blender 用の読み取り専用スクリプトで、変形後の座標や三角形同士の交差候補を取得できます。

[指の断面計測](measurements/README.ja.md)で、曲げたときに最も薄くなる箇所も調べられます。

GitHub の「Code → Download ZIP」と「Source code」には計測ツールも含まれます。スキルだけを使う場合は、冒頭のリンクから入手してください。

## 研究とシミュレーションの参考例

曲がる順番の例は[素早い握りと開き](https://doi.org/10.3390/biomimetics8020244)と[円筒の把持](https://pubmed.ncbi.nlm.nih.gov/22526512/)を参照してください。軟部組織の参考例は、接触の分担を試せる [OpenOPPAI](https://openoppai.com/) と胸部の揺れを計算する [NatuPy](https://github.com/mino-minomushi/NatuPy) です。どちらもシミュレーションで、NatuPy は接触を扱いません。

## ライセンス

本文と付属コードは [MIT ライセンス](LICENSE) です。人体モデル、リグ、制作データは含みません。
