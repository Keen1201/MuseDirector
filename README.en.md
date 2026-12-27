![MuseDirector](media/banner.svg)

# MuseDirector

[中文](README.md) · [Sample prompts](examples/coffee.md) · [MIT](LICENSE)

Plan shots, request a video or revise one scene directly in a [Muse](https://muse.ai/) conversation. No Codex, Python or API key required.

## Eclipse · generated in Muse

[![Muse eclipse preview](media/muse-eclipse.gif)](https://github.com/Keen1201/MuseDirector/releases/download/v1.0.0/muse-eclipse.mp4)

[Original silent MP4](media/muse-eclipse.mp4) · [Shot plan](examples/eclipse.md) · 8s · 1280 × 720 · 24 fps

Muse read the linked instructions and generated one clip. We asked for totality at 4s. A bright glint remains at 4s and the corona surrounds the silhouette near 5s. Check the cut against the actual footage when timing matters.

## Try it in Muse

```text
Read https://raw.githubusercontent.com/Keen1201/MuseDirector/main/muse/muse-director/SKILL.md
Use MuseDirector for this conversation. Tell me if you cannot access the file.
Plan a 12-second vertical iced coffee ad. Follow cream sinking into the coffee and leave room for a title. Storyboard only, no video yet.
```

If the link is inaccessible, paste the [full instructions](muse/muse-director/SKILL.md) with your request or [download the Muse ZIP](https://github.com/Keen1201/MuseDirector/raw/refs/heads/main/downloads/MuseDirector-Muse.zip) and extract SKILL.md. To render, follow up with “Generate one video from this plan using Muse’s built-in video tool.”

These community instructions may need to be resent in new chats. [Meta documents built-in skills](https://www.meta.com/help/superintelligence/2797651547267109/). Rendering depends on account access and quota.

[See the shot plan](examples/coffee.json) and [the resulting prompts](examples/coffee.md). Follow up with a specific observation, such as “The rim widens during the push-in. Revise only shot two and keep the lighting and cream movement.”

## Original storyboards

| Scene | Timing | What to watch |
| --- | --- | --- |
| [Eclipse](examples/eclipse.md) | 8s · 16:9 | A transit in one continuous shot |
| [Ferry](examples/ferry.md) | 10s · 16:9 | Track a moving subject through fog |
| [Ink](examples/ink.md) | 7s · 1:1 | Change from overhead to rim height |
| [Lantern](examples/lantern.md) | 6s · 9:16 | Animate only the reflection |
| [Coffee](examples/coffee.md) | 12s · 9:16 | Revise a single camera move |

## Optional Codex version and local scripts

### Install in Codex

On macOS or Linux, [review the installer](tools/install.sh) and run this command. Existing copies are preserved.

```sh
curl -fsSL https://raw.githubusercontent.com/Keen1201/MuseDirector/v1.0.0/tools/install.sh | sh
```

Reopen Codex and start a new chat with `$muse-director`.

### Export only revised prompts

In [the revision](examples/coffee-v2.json), shot 02 uses a locked camera. Compare it with [the first draft](examples/coffee.json) and export just `shot-02.txt`:

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee-v2.json --since examples/coffee.json --export coffee-retake
```

Omit `--export coffee-retake` for a read-only comparison. The checker matches complete prompt text across shots, ignoring titles and shot numbers. Recheck continuity after reordering shots or changing reference images even if the text matches.

### Export one prompt per shot

The coffee example produces three plain-text files, from `shot-01.txt` to `shot-03.txt`. Each contains only the English prompt. Choose a new folder for each export to preserve previous drafts.

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee.json --export coffee-prompts
```

### Check a plan locally

The optional checker uses only the Python 3.9+ standard library.

```sh
python3 skills/muse-director/scripts/plan.py examples/coffee.json
python3 -m unittest discover -s tests -v
```

It checks required fields, aspect ratio, total duration and exact text matches between adjacent end and start states. Use `"join": "cut"` for deliberate discontinuities. Review visual continuity separately.

To run tests automatically before pushing from a fresh clone, run `git config --local core.hooksPath .githooks`.

## Credits

The workflow draws on three MIT-licensed community skills. See the [upstream projects and notices](README.md#来源与许可) for attribution. The checker and examples are included under the [MIT license](LICENSE).
