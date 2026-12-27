<p align="center"><img src="skills/muse-director/assets/logo.png" width="112" alt="MuseDirector"></p>

# MuseDirector

[中文](README.md) · [Sample prompts](examples/coffee.md) · [MIT](LICENSE)

Plan shots, request a video or revise one scene directly in a [Muse](https://muse.ai/) conversation. No Codex, Python or API key required.

## Try it in Muse

```text
Read https://raw.githubusercontent.com/Keen1201/MuseDirector/main/muse/muse-director/SKILL.md
Use MuseDirector for this conversation. Tell me if you cannot access the file.
Plan a 12-second vertical iced coffee ad. Follow cream sinking into the coffee and leave room for a title. Storyboard only, no video yet.
```

If the link is inaccessible, paste the [full instructions](muse/muse-director/SKILL.md) with your request or [download the Muse ZIP](https://github.com/Keen1201/MuseDirector/raw/refs/heads/main/downloads/MuseDirector-Muse.zip) and extract SKILL.md. To render, follow up with “Generate one video from this plan using Muse’s built-in video tool.”

These community instructions may need to be resent in new chats. [Meta documents built-in skills](https://www.meta.com/help/superintelligence/2797651547267109/). Rendering depends on account access and quota. This workflow has not been verified in a live Muse account.

[See the shot plan](examples/coffee.json) and [the resulting prompts](examples/coffee.md). Follow up with a specific observation, such as “The rim widens during the push-in. Revise only shot two and keep the lighting and cream movement.”

## Optional Codex version and local scripts

### Install in Codex

[Download the ZIP](https://github.com/Keen1201/MuseDirector/archive/refs/heads/main.zip) and extract it. From the extracted repository on macOS or Linux, run the commands below. An existing installation is preserved.

```sh
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest" && test ! -e "$dest/muse-director" && cp -R skills/muse-director "$dest/"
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

## Credits

The workflow draws on three MIT-licensed community skills. See the [upstream projects and notices](README.md#来源与许可) for attribution. The checker and examples are included under the [MIT license](LICENSE).
