# Temu KR Listing Skill

**Temu 韩国站商品图文生成助手 · 테무 한국 상품 등록 AI 스킬**

An independent, open-source Agent Skill for Temu Korea sellers: product imagery, Korean listing copy, search-keyword research and preflight checks.

[中文](#中文) · [한국어](#한국어) · [English](#english) · [安装与更新 / Installation](docs/INSTALL.md) · [更新日志](CHANGELOG.md)

> Version 1.2.0 | MIT | Unofficial community project. Not affiliated with or endorsed by Temu or NAVER.

## 中文

上传商品实拍图、商品名称和已有规格，即可按韩国站发品场景制作素材。适用于商家及运营人员，不需要本项目额外提供 API Key；联网、生图和本地文件处理能力取决于所使用的 AI 客户端。

| 功能 | 内容 |
| --- | --- |
| 商品图 | SKU 主图、3–10 张轮播图、详情图、场景及细节图 |
| 韩语文案 | 标题、卖点、描述，结合实际商品信息 |
| 韩国 SEO | 优先 NAVER Shopping Insight / DataLab 等可核验数据，排除无关热词 |
| 合规预检 | 商品真实还原、SKU 数量、图片尺寸/比例/大小、品牌及环保营销限制 |

**使用示例**

- 上传商品实拍图：按 Temu 韩国站规则生成完整韩语商品图文。
- 生成六张非服装类轮播图，保持商品外观和实际销售数量不变。
- 优化韩语标题，结合韩国搜索趋势，不添加未经证实的卖点。
- 检查这些图片是否符合发品规格，只审核不重新生成。

无第三方品牌及 Logo；只有确认商品自身品牌后才可保留。禁止环保营销描述和视觉暗示；依法必须保留的真实标识不得篡改。不虚构尺寸、材质、认证、销量或搜索热度。缺少事实时标明待确认。

## 한국어

테무 한국 판매자를 위한 독립형 오픈소스 AI 스킬입니다. 실제 상품 사진과 상품명, 확인된 규격 및 SKU 정보를 입력하면 한국어 상품명·주요 특징·설명과 상품 이미지 제작을 지원합니다.

- SKU 대표 이미지, 추가 이미지, 상세 이미지 제작
- 네이버 쇼핑 인사이트 및 데이터랩 등 확인 가능한 검색 동향 활용
- 실제 상품의 형태, 색상, 구성 및 수량 유지
- 타 브랜드명·로고와 친환경 마케팅 표현 제외
- 이미지 규격 및 사실 일치 여부 사전 점검

사용 예: “이 상품 사진을 바탕으로 테무 한국 상품 등록용 이미지와 한국어 상품 설명을 만들어 주세요.”

검색량 또는 상품 정보가 확인되지 않으면 추정치를 사실처럼 표시하지 않습니다. 실제 인증이나 법정 표시를 임의로 변경하지 않습니다. 테무 공식 도구가 아니며 등록 승인이나 판매 성과를 보장하지 않습니다.

## English

Upload actual product photos, product names, and confirmed specifications to generate Korean-language listing copy and product imagery for Temu Korea. The skill supports image-only, copy-only, full listing, revision and review workflows.

- Korean titles, selling points and descriptions grounded in real product facts.
- Korean search-term research where live sources are available.
- SKU-aware hero images, carousel images and detail imagery.
- Strict third-party brand and environmental marketing filters.
- Technical image checks, plus visual and factual review.

Example: “Create Korean listing assets for this product based on Temu Korea requirements. Preserve the actual product and SKU contents.”

No paid API or server is bundled; web access, image generation, and local execution depend on the host. This is not an official approval or automatic listing-submission service.

## Installation & updates

**v1.2.0 ChatGPT-first:** all operating instructions are embedded in SKILL.md; native image generation and search are used when available. No required scripts or external skill resources. For ZIP imports choose the minimal ChatGPT plugin or standalone skill archive (see installation guide). The diagnostic marker is documented in the skill; test installed loading before production use.

See [docs/INSTALL.md](docs/INSTALL.md) for supported GitHub marketplace installation, manual ZIP import, and update limitations.

```bash
codex plugin marketplace add zeaner/temu-kr-listing-skill
codex plugin marketplace upgrade temu-kr-listing
```

Select **Temu KR Listing Skill** in a supported desktop plugin directory after adding the marketplace. Workspace administrators may configure GitHub marketplace sync where available. ZIP imports are separate copies, not auto-updating installs.

## Source and repository

The rules summarize seller-facing quick-listing page guidance and help dialogs as collected on 2026-12-15; stricter defaults and additional editorial restrictions are labeled separately. Live upload validation and platform review take precedence. See the [skill](plugins/temu-kr-listing-skill/skills/temu-kr-listing-skill/SKILL.md) and its [rules](plugins/temu-kr-listing-skill/skills/temu-kr-listing-skill/references/temu-kr-rules.md).

Report reproducible issues via [GitHub Issues](https://github.com/zeaner/temu-kr-listing-skill/issues). Remove customer information, seller credentials and confidential business details before posting. This repository does not require sending product assets to a project-operated server. Your AI host's own data policies still apply.

[MIT License](LICENSE). Temu and NAVER names identify the relevant services; their trademarks remain with their respective owners.
