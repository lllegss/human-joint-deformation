# Human Joint Deformation 計測ツール（オプション）

[English guide](README.md)

関節の変形を数値で調べたいときに使う。標準スキルと別のフォルダに展開し、必要なスクリプトを読み込む。標準スキルへの追加や上書きは不要。計測結果は、目で確認する箇所を絞るために使う。

操作量、カメラ、体形をそろえ、同じ部位の基本姿勢・曲げの途中・最大屈曲・戻りを比較する。肩なら鎖骨と肩甲骨、股関節なら骨盤の動きも確認する。体全体の移動を関節のずれに含めない。

## 手指・足指の断面

次の例を `samples.json` として保存し、このフォルダで `python scripts/digit_thickness.py samples.json` を実行する。[計測スクリプト](scripts/digit_thickness.py)は Python 3.9 以降の標準ライブラリで動く。

```json
{"little":{"rest":[[[0,1,0],[0,-1,0]],[[0,1,1],[0,-1,1]],[[0,1,2],[0,-1,2]]],"posed":[[[0,1,0],[0,-1,0]],[[0,0.5,1],[0,-0.5,1]],[[0,1,2],[0,-1,2]]]}}
```

各ラベルに根元から先へ三次元の点対を3組以上並べ、同じ皮膚の位置・単位・縮尺で対応させる。両端は方向の推定だけに使う。前後の点対の中点を結んだ軸に直角な成分を測り、基本姿勢に対する比が最小の断面を `thinnest` に出す。例では中央の index 1（0始まり）が 0.5。幅は別の組で測る。急な折れ目では点対を増やして断面も目で見る。比だけでは面の反転や接触の変化は分からない。

## 共通の計測

[scripts/joint_probe.py](scripts/joint_probe.py) は Python 3.9 以降の標準ライブラリで動く。展開した計測ツールの `scripts` フォルダで Python を起動し、次の例を実行する。

```python
import joint_probe as jp

# 0 始まりの頂点番号。面の周囲を一方向にたどる順で指定する。
points = [(0, 0, 0), (2, 0, 0), (2, 1, 0), (0, 1, 0)]
faces = [(0, 1, 2, 3)]
print(jp.face_metrics(points, faces)[0])

# 曲げの途中で一つの隅が内側に入り込む例
points[2] = (0.4, 0.2, 0)
assert jp.face_metrics(points, faces)[0]["folded"]
```

- `face_metrics(points, faces, region=None)` の入力は XYZ 座標列、三角面・四角面の頂点番号列、任意の対象頂点番号。対象頂点を一つでも含む面について、面番号をキーに結果を返す。
- `edge_ratio` は最長辺と最短辺の比。長さゼロの辺を含むときは `None`。細長い面の偏りを探す目安で、合格値は設けない。
- `degenerate` は辺や隅のつぶれ、`folded` は四角面の隅の法線が平均と逆を向く場合などの候補。凹面でも反応し、面全体が一緒に裏返る場合は検出できない。三角化されたデータから元の四角面のねじれは判定できない。
- `bone_deviation(expected, actual)` は、骨に固定した仮想点と実際の同じ皮膚頂点の距離を、入力と同じ単位で集計する。順序、座標空間、単位をそろえる。中央値と90パーセンタイルを元版と比べ、柔らかい部位ではずれを許容する。

頂点や面の順序が変わる出力では、番号をそのまま対応付けない。三角形同士の交差は使用環境の検出機能があれば併用する。相互に離れた面同士の接触と、隣接する面の局所的なつぶれを分けて記録する。

## Blender で直接読む場合

[blender_probe.py](scripts/blender_probe.py) は Blender 内の Python 専用。現在のシーンを読み取る。計測ツールの `scripts` フォルダを Blender 内の Python の検索先に含める。次の変数は対象モデルに合わせる。

- `mesh` と `rig` はメッシュとアーマチュアのオブジェクト。評価前後で頂点・面の対応が保たれるものを使う。
- `ids` は調べる範囲の頂点番号リスト。`groups` は任意の本数の骨名と各骨に追従させたい頂点番号リストの辞書。

```python
import joint_probe as jp
import blender_probe as bp

def capture():
    return bp.snapshot(mesh, rig, groups.keys())

# 基本姿勢で記録する
rest = capture()
pairs_before = bp.crossings(rest, ids)
```

対象リグでポーズを変えてから、同じ Python セッションで次を実行する。

```python
posed = capture()
pairs_after = bp.crossings(posed, ids)
metrics = jp.face_metrics(posed["points"], posed["faces"], ids)
suspects = [i for i, m in metrics.items() if m["degenerate"] or m["folded"]]
print(bp.measure(rest, posed, groups))
```

骨を測らない場合は `bp.snapshot(mesh)` だけでよい。寸法は mm。必要に応じて `mm_per_unit` を指定する。`crossings` は共有頂点のない三角形の交差候補を返す。片方だけが選択範囲にかかる組も含む。交差の深さや見え方は別途確認する。

## 補助骨のある手首など

遠位の骨の頭が関節中心でローカル +Y が末端方向のとき、`bp.bands(rest, ids, proximal, distal, distance=20, half_width=6, radius=32)` で両側の頂点群を作れる。引数の骨名と寸法は各リグに合わせる。軸や支点が異なるときは手動で頂点群を選ぶ。

同じ支点・軸で半角追従する補助骨を使う場合、両端の寄与を a, b として、両方から h/2 ずつ補助骨へ移せば総和を保てる。0 ≤ h ≤ 2 min(a,b) の範囲で試す。小角度での近似なので、深く曲げたときとひねりを加えたときも確認する。

## 計測ツールの動作確認

この README があるフォルダで実行する。2行目は Blender を利用する場合のみ実行する。テスト用の形状を作るため、人体モデルの読み込みは不要。

```sh
python -m unittest discover -s tests -v
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P tests/blender_smoke.py
```
