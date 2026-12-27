![MuseDirector](media/banner.svg)

# MuseDirector

[English](README.en.md) · [查看完整提示词](examples/coffee.md) · [MIT](LICENSE)

在 [Muse](https://muse.ai/) 对话里做分镜、生成短片或修改单个镜头。Muse 版只有一份独立指令，无需 Codex、Python 或 API 密钥。

## Muse 实测 · 日食

[![Muse 日食实测预览](media/muse-eclipse.gif)](https://github.com/Keen1201/MuseDirector/releases/download/v1.0.0/muse-eclipse.mp4)

[原始无声 MP4](media/muse-eclipse.mp4) · [分镜方案](examples/eclipse.md) · 8 秒 · 1280 × 720 · 24 帧/秒

Muse 读取指令后生成了一条短片。目标是第 4 秒全食，实测第 4 秒仍有钻石光，接近第 5 秒才出现完整日冕。需要精确卡点时，请以成片为准。

## 在 Muse 里直接用

新开一个 Muse 对话，复制下面整段，把最后一句换成你的创意。

```text
请读取 https://raw.githubusercontent.com/Keen1201/MuseDirector/main/muse/muse-director/SKILL.md
将 MuseDirector 作为本次对话的视频导演指令。读不到文件请告诉我。
只做分镜，先不生成视频。设计一支 12 秒竖屏冰咖啡广告，重点拍奶油沉入杯底，最后留白。
```

如果 Muse 无法读取链接，打开[单文件指令](muse/muse-director/SKILL.md)，复制全文和需求一起发送。也可[下载 Muse 专用 ZIP](https://github.com/Keen1201/MuseDirector/raw/refs/heads/main/downloads/MuseDirector-Muse.zip)，解压后使用里面的 `SKILL.md`。

确认方案后，在同一对话发送：

> 按刚才的方案直接生成一条视频，使用 Muse 内置视频功能。如果当前无法生成，请告诉我原因。

这是社区制作的对话指令。[Meta 官方技能说明](https://www.meta.com/help/superintelligence/2797651547267109/)描述的是内置能力。新对话可能需要重新发送指令。能否实际出片取决于当前账号提供的视频功能和额度。

## 试拍一杯冰咖啡

> MuseDirector，做一支 12 秒竖屏冰咖啡广告。重点拍奶油落进黑咖啡的过程，最后给标题留白。

| 时间 | 画面 | 摄影 |
| --- | --- | --- |
| 0–4 秒 | 细流停止，冰块下方留下一道白色弧线 | 固定近景 |
| 4–9 秒 | 从同一道弧线开始，奶油分成细丝沉到杯底 | 缓慢推进 |
| 9–12 秒 | 切回整杯，一滴冷凝水滑落，最后一秒静止 | 正面固定，上方留白 |

[查看分镜数据](examples/coffee.json) 或 [复制三个镜头的英文提示词](examples/coffee.md)。如果第二镜的杯子变形了，可以接着说：

> MuseDirector，第二镜推进时杯口变宽了。保留奶油的动作和光线，只改第二镜，告诉我如何检查效果。

## 原创分镜库

| 场景 | 时长与画幅 | 看点 |
| --- | --- | --- |
| [日食](examples/eclipse.md) | 8 秒 · 16:9 | 固定机位，一镜到底 |
| [雾中渡轮](examples/ferry.md) | 10 秒 · 16:9 | 雾中跟拍，跨镜保持航向 |
| [水墨](examples/ink.md) | 7 秒 · 1:1 | 从俯拍切至瓷碟边缘 |
| [雨夜灯笼](examples/lantern.md) | 6 秒 · 9:16 | 保持主体静止，只动水中倒影 |
| [冰咖啡](examples/coffee.md) | 12 秒 · 9:16 | 只修改第二镜的机位 |

## 可选的 Codex 版本与本地脚本

以下内容仅供 Codex 和本地脚本用户使用。Muse 对话版无需执行这些步骤。

### 安装到 Codex

在 macOS 或 Linux 上可先[查看安装脚本](tools/install.sh)，再用一条命令安装。已有版本会保留。

```sh
curl -fsSL https://raw.githubusercontent.com/Keen1201/MuseDirector/v1.0.0/tools/install.sh | sh
```

重新打开 Codex，在新对话中输入 `$muse-director` 和创意。也可以手动把整个 [muse-director](skills/muse-director) 文件夹复制到 Codex 的 skills 目录。

### 只导出改过的镜头

把第二镜从推进改成固定机位，其他镜头保持原样。对比[初稿](examples/coffee.json)和[修改稿](examples/coffee-v2.json)：

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee-v2.json --since examples/coffee.json --export coffee-retake
```

| 新版镜头 | 对比结果 | 导出文件 |
| --- | --- | --- |
| 01 | 提示词与原镜头 01 相同 | — |
| 02 | 摄影机改为固定机位 | `shot-02.txt` |
| 03 | 提示词与原镜头 03 相同 | — |

去掉 `--export coffee-retake` 只看对比。脚本对照两版最终提示词全文，忽略标题和镜头编号。即使文字没变，调换顺序或修改参考图后也要复查接缝。

### 逐镜导出提示词

运行下面的命令，得到 `shot-01.txt`、`shot-02.txt` 和 `shot-03.txt`。每个文件只包含一镜的英文提示词，可直接复制。再次导出时请换一个新目录，已有目录会保留。

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee.json --export coffee-prompts
```

### 本地检查

可选脚本只使用 Python 3.9+ 标准库，无需 API 密钥。在仓库根目录运行：

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee.json
python3 -m unittest discover -s tests -v
```

脚本检查字段、比例、总时长和连续镜头的首尾文字。刻意切换场景时设置 `"join": "cut"`。文字相同无法保证成片一致，仍需查看生成结果。详见[数据格式](skills/muse-director/references/plan.md)。

在新克隆的仓库里，可开启推送前自动测试，执行 `git config --local core.hooksPath .githooks`。

## 来源与许可

本项目采用 MIT 许可。工作流参考了以下三个社区项目，重新编写了指令，并加入本地分镜检查器。各项目的授权文件随技能分发。

| 上游项目 | 参考内容 | 许可 |
| --- | --- | --- |
| [masonmosen/muse-video-prompt-skill](https://github.com/masonmosen/muse-video-prompt-skill) | 分段提示词与复查 | [MIT](skills/muse-director/notices/masonmosen.txt) |
| [LuoJiangYong/muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill) | 从创意到分镜的规划 | [MIT](skills/muse-director/notices/LuoJiangYong.txt) |
| [Jasper1277/muse-video-replica](https://github.com/Jasper1277/muse-video-replica) | 参考画面分析与定向修改 | [MIT](skills/muse-director/notices/Jasper1277.txt) |
