# Human Joint Deformation

**人体関節の変形と折れ込み**　｜　[スキルをダウンロード](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-skill.zip) · [スキル本文](skills/human-joint-deformation/SKILL.md) · [English](README.en.md) · [MIT](LICENSE)

3D人体モデルの関節を曲げたとき、どこまでが自然な折れ込みで、どこから直すべきかを判断するためのAIスキルです。肩、肘、手指、股関節、膝、足首、首や背骨などに使えます。判断手順はソフトを問わず、目視だけでも使えます。

| 状態 | 注目する点 |
|---|---|
| 基本姿勢 | 意図した接触か、元からある貫通か、編集で生じた貫通か。 |
| 動作中 | 内側の肉が寄り、外側の厚みを保ったまま、伸ばすと滑らかに戻るか。 |
| 面の変形 | 交差の有無にかかわらず、一枚の面がつぶれたり、ねじれたりしていないか。 |

たとえば、深く曲げた肘の内側に隠れる重なりは残せます。曲げる途中の一瞬だけ外側が尖る場合は、その前後を細かく動かし、同じ面を追います。

## 使い方

Codex では、次のように依頼できます。

> $human-joint-deformation しゃがむ途中で股下が片側に引かれます。基本姿勢から戻りまで比較し、残していい接触と直すべき変形を分けてください。今回は調査だけで、モデルは変更しないでください。

> $human-joint-deformation 腕を上げたときの肩先のくぼみを改善してください。原本と顔を保護し、まず補正を足さず、鎖骨・肩甲骨・上腕の連動を確認してください。

上の ZIP を展開すると、`SKILL.md` を含む [スキルフォルダ](skills/human-joint-deformation) が入っています。[Agent Skills](https://agentskills.io/specification) 対応の AI にはこのフォルダ一式を渡します。Codex で全プロジェクトに使うには、このフォルダを `$CODEX_HOME/skills/` にコピーします。未設定の場合は `~/.codex/skills/` です。同名のフォルダがある場合は、手元の変更を確認してから更新してください。

他の環境では [SKILL.md](skills/human-joint-deformation/SKILL.md) をレビュー手順として直接使えます。リグの操作や再生には、その環境でモデルを操作できる手段が必要です。モデルを共有できない場合は、同じ視点の基本姿勢・途中・最大屈曲・戻りの画像が役立ちます。

## 任意の計測

- Python 3.9 以降の標準ライブラリで、三角面・四角面の辺の長さの比、退化、四角面の折り返し候補、骨への追従のずれを調べられます。
- Blender 用の読み取り専用スクリプトを使えば、変形後の座標や三角形同士の交差候補も取得できます。

[計測ガイドと使用例](skills/human-joint-deformation/references/measurement.md)

## テスト

リポジトリのルートで実行します。後者は Blender が使える場合のみ実行してください。

```sh
python -m unittest discover -s tests -v
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P tests/blender_smoke.py
```

## ライセンス

本文と付属コードは [MIT ライセンス](LICENSE) です。人体モデル、リグ、制作データは含みません。
