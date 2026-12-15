# 安装与更新 / 설치 및 업데이트 / Installation

This repository is the central source. A compatible AI host is required; image generation, web access, and file execution are host capabilities, not provided by the repository.

## 1. GitHub Marketplace (recommended where supported)

Use a recent Codex CLI:

```sh
codex plugin marketplace add zeaner/temu-kr-listing-skill
codex plugin marketplace list
```

The catalog is named `temu-kr-listing`. In a supported ChatGPT desktop app, open the Plugins Directory, choose the marketplace, and install **Temu KR Listing Skill**. Restart the desktop app if needed. This is a Git-backed marketplace, not a public directory listing.

Refresh after new commits/releases:

```sh
codex plugin marketplace upgrade temu-kr-listing
```

Check the installed plugin version and restart/reload as the host requires. No universal background update guarantee for independent personal accounts.

Workspace administrators with the feature can import this GitHub marketplace from their admin plugin settings and use managed daily sync. This applies to their workspace, not unrelated merchants' personal accounts.

## 2. ChatGPT web ZIP import (fallback)

Download the repository, then package only the `plugins/temu-kr-listing-skill/` folder (including plugin.json and skills). A ready-to-import archive can be made locally:

```sh
git clone https://github.com/zeaner/temu-kr-listing-skill.git
cd temu-kr-listing-skill
python scripts/package_plugin.py
```

The build creates three archives: the full portable plugin, a minimal ChatGPT plugin containing only plugin.json and SKILL.md, and a standalone skill containing only SKILL.md in its named folder. For ordinary ChatGPT prefer the standalone skill upload if offered; alternatively use the minimal plugin ZIP. Do not upload the outer GitHub Actions artifact or the standalone skill ZIP to a plugin-only importer.

In ChatGPT web, if the account supports ZIP import, open Plugins, choose Add ZIP file, and select the resulting file under dist/. Alternatively use the host's standalone skill upload feature if available, with the complete skill directory. A manually imported ZIP is a separate copy and does not automatically receive the author's GitHub updates; repeat import or use the host's update option after new versions.

## 3. Direct Agent Skill install

Use the host's documented skill location and install the whole folder `plugins/temu-kr-listing-skill/skills/temu-kr-listing-skill/`, not just SKILL.md. For Codex user-local skills on macOS/Linux:

```sh
git clone https://github.com/zeaner/temu-kr-listing-skill.git ~/temu-kr-listing-skill
mkdir -p ~/.agents/skills
ln -s ~/temu-kr-listing-skill/plugins/temu-kr-listing-skill/skills/temu-kr-listing-skill ~/.agents/skills/temu-kr-listing-skill
```

Review the source before installing. If the destination already exists, don't overwrite it blindly. For updates: `git -C ~/temu-kr-listing-skill pull --ff-only`, then reload the client. For clients that do not support links, copy the updated complete directory. Follow the client's own documentation for other platforms.

## 4. Installed loading test / 安装自检

In a fresh chat explicitly select the installed skill and ask it to read its installed instructions, report the version and diagnostic marker, and stop without generating images. Expected marker is documented in SKILL.md; do not include it in the test prompt. If reading fails, report the error rather than using GitHub or conversation history as proof of success. Test the standalone skill and minimal plugin separately. ZIP imports do not auto-sync; compatibility is not established until actual loading succeeds.

## 4. 使用 / 사용

中文：上传实拍图及商品参数，输入“使用 Temu KR Listing Skill 生成韩语商品标题、描述及轮播图”。只要求文案或审核时不额外生图。

한국어: 실제 상품 사진과 확인된 정보를 올린 후 “Temu KR Listing Skill로 한국어 상품명, 설명, 상품 이미지를 만들어 주세요”라고 요청하세요.

If current NAVER data or image tools are unavailable, the skill must disclose that and use supported fallbacks. Do not submit unverified assets.

## 5. Optional local image check

```sh
python -m pip install Pillow
python plugins/temu-kr-listing-skill/skills/temu-kr-listing-skill/scripts/check_images.py --kind non-apparel --carousel img1.jpg img2.jpg img3.jpg
```

Only technical specifications are validated; human visual/factual review is still required.

## Official documentation

- https://developers.openai.com/plugins/build/plugins
- https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github
- https://help.openai.com/en/articles/20001256-plugins-in-chatgpt
- https://help.openai.com/en/articles/20001066-skills-in-chatgpt

Installation instructions are based on available documentation as of 2026-12-15; end-to-end installation has not yet been verified for this project. Check account and client availability.
