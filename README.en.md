<p align="center"><img src="skills/muse-director/assets/logo.png" width="112" alt="MuseDirector"></p>

# MuseDirector

[中文](README.md) · [Sample prompts](examples/coffee.md) · [MIT](LICENSE)

A community Codex skill for planning short videos for Muse Video. Turn a brief into a timed storyboard, copy each English prompt separately, or revise one shot after reviewing a render. The skill does not access your Muse account or render video.

## Try it

> $muse-director Plan a 12-second vertical iced coffee ad. Follow the cream as it sinks into the coffee and leave room for a title in the last shot. Explain in English.

[See the shot plan](examples/coffee.json) and [the resulting prompts](examples/coffee.md). Follow up with a specific observation, such as “The rim widens during the push-in. Revise only shot two and keep the lighting and cream movement.”

## Install

[Download the ZIP](https://github.com/Keen1201/MuseDirector/archive/refs/heads/main.zip) and extract it. From the extracted repository on macOS or Linux, run the commands below. An existing installation is preserved.

```sh
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest" && test ! -e "$dest/muse-director" && cp -R skills/muse-director "$dest/"
```

Reopen Codex and start a new chat with `$muse-director`.

## Export only revised prompts

In [the revision](examples/coffee-v2.json), shot 02 uses a locked camera. Compare it with [the first draft](examples/coffee.json) and export just `shot-02.txt`:

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee-v2.json --since examples/coffee.json --export coffee-retake
```

Omit `--export coffee-retake` for a read-only comparison. The checker matches complete prompt text across shots, ignoring titles and shot numbers. Recheck continuity after reordering shots or changing reference images even if the text matches.

## Export one prompt per shot

The coffee example produces three plain-text files, from `shot-01.txt` to `shot-03.txt`. Each contains only the English prompt. Choose a new folder for each export to preserve previous drafts.

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee.json --export coffee-prompts
```

## Check a plan locally

The optional checker uses only the Python 3.9+ standard library.

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee.json
python3 -m unittest discover -s tests -v
```

It checks required fields, aspect ratio, total duration and exact text matches between adjacent end and start states. Use `"join": "cut"` for deliberate discontinuities. Review visual continuity separately.

## Credits

The workflow draws on three MIT-licensed community skills. See the [upstream projects and notices](README.md#来源与许可) for attribution. The checker and examples are included under the [MIT license](LICENSE).
