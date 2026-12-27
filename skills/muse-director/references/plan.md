# 分镜数据格式

用 UTF-8 保存 JSON，运行 `python3 scripts/plan.py 文件路径`（从技能目录运行）。默认只读文件，输出 Markdown，失败时返回非零退出码。

```json
{
  "seconds": 4,
  "ratio": "9:16",
  "subject": "A red paper boat on a shallow pond.",
  "shots": [{
    "seconds": 4,
    "title": "纸船离岸",
    "start": "The boat touches the left bank.",
    "action": "A ripple carries it toward the center.",
    "camera": "Static overhead wide shot.",
    "light": "Diffuse morning light.",
    "sound": "A single water drop.",
    "end": "The boat floats at frame center."
  }]
}
```

总时长和各镜时长均为正整数秒。比例用两个正整数加英文冒号。每镜可加 join 字段，默认 match，要求 start 与上一镜 end 逐字相等。明确跳切使用 cut。标题放中文，其他描述写完整英文句子。用户要求小数秒时保留原精度并手动核算。

脚本只验证结构和文字相等。另行检查动作能否按时完成、起止画面是否符合运镜、参考图和提示词是否冲突。

用户要求按镜头导出时，用 `python3 scripts/plan.py 分镜.json --export 新目录`。验证通过后按顺序生成 shot-01.txt 等纯文本提示词，不含标题。目标目录已存在时停止，保留旧稿。

## 版本对比

运行 `python3 scripts/plan.py 新稿.json --since 旧稿.json`。两版均先校验。每个新镜头按完整提示词找首个相同的旧镜头。NEW 表示旧稿里没有完全相同的提示词，标题和编号不参与匹配。只列新版，删除的旧镜头不单列。加 `--export 新目录` 只导出 NEW，沿用新版编号，无变化时不建目录。外部参考图和模型参数不在对比范围内，文字一致时也要检查剪接和参考素材。
