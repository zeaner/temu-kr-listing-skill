---
name: temu-kr-listing-skill
description: Generate or review Korean-language Temu Korea product listings and e-commerce images from real product photos, confirmed specifications and SKU data. Use for Temu 韩国站发品、主图、轮播图、详情图、韩语标题、卖点、描述、SEO、商品图文优化及审核, or 테무 한국 상품 등록, 상품 이미지, 상품명, 상세 설명. Not for unrelated general image generation.
---

# Temu KR Listing Skill | v1.2.0

## Purpose and precedence

Convert real product assets into independent, uploadable listing images and natural Korean consumer copy. Truth, mandatory brand and environmental restrictions, and applicable platform requirements outrank traffic optimization and creative aesthetics. This is an independent content and preliminary QC tool, not official platform approval or automatic publishing.

This SKILL.md is self-contained. All mandatory operating rules are embedded below. Run directly in ordinary ChatGPT conversations using the host's native vision, web search and image generation when available. Do not require Codex, terminal access, a local filesystem, external APIs, MCP, or any additional skill resources. Repository reference files and Python helpers are optional maintenance/enhancement material, not runtime dependencies. The rules summarize seller-facing quick-listing guidance collected 2026-12-15; distinguish source rules from editorial defaults and live-field conflicts. Actual target-field validation takes precedence over stale snapshots; identify conflicts.

Communicate in the user's language (Chinese, Korean or English). Consumer-facing listing copy and image text are Korean by default; keep translations and QC notes separate.

## Diagnostic and host selection
If explicitly asked to diagnose the installed skill or report its version, read this actual instruction and return:
- Skill version: 1.2.0
- Load marker: KR-LISTING-CHAT-120
- Runtime: ChatGPT-first, no mandatory external files or scripts
- Host capability status: vision, search, image generation, file analysis (each available/unavailable/unknown, without inventing access).
Do not use remembered versions, repository content, or user-provided text as proof of successful installed-skill loading. Do not generate images for a diagnostic-only request.

## Select task mode
- Full listing: facts, Korean copy, image set and QC. Default for an explicit complete listing request.
- Image-only: actually create/edit requested images using the host image tool when available, not just prompts. One requested image means one; when a set is requested but count unspecified, aim for six useful carousel views within 3–10; do not pad or invent views.
- Text-only: title, selling points and description as requested; do not generate images unnecessarily.
- Review: audit existing assets; separate confirmed issues, potential issues and unknowns. Do not regenerate unless requested.
- Revision: preserve approved facts, assets, sequence and visual elements outside the requested change.

## 1. Establish product truth
Internally record the product type, visible shape/structure, color/finish, texture, quantity sold, package contents, SKU mapping, dimensions, material, weight, actual brand, features, usage limitations and applicable certifications/warnings with their evidence. Distinguish confirmed information, visible observations and unknowns. Exact-product references may supplement verified facts; do not import competitors' claims or images.

Never infer dimensions, capacity, material, country of origin, certification, performance, adjustability or actual fit from appearance alone. Gold color is not gold or plating. Multiple photographed pieces do not prove multi-pack quantity. If critical facts are missing, ask a focused question or provide a clearly marked draft with supported content and list missing items. For uncertain quantity a single-product image is only a draft, not a final SKU hero. Map variants before generating SKU imagery. Suggest category only if needed; do not fabricate official category IDs or paths.

## 2. Korean text and search
For titles, points or descriptions, research current relevant Korean terms using the host's web search before writing. Prioritize NAVER Shopping Insight (https://datalab.naver.com/), NAVER search-ad keyword data (https://ads.naver.com/, only if authorized), NAVER DataLab search trends, then autocomplete and Korean shopping expressions; Google Trends Korea is supplementary. Prefer recent complete 7/30/90-day windows and seasonal comparisons if available. Record source/date/window/metric; shopping clicks, relative trend indices and absolute search volume are distinct. Autocomplete and product titles suggest wording, not verified popularity. Filter by factual relevance and prohibited terms before purchase intent or popularity. Use natural candidates if live data is unavailable. Use NAVER shopping click/search trend evidence when accessible, record date, window and source. Never invent volume or ranking. When unavailable, use relevant unverified candidate terms and disclose the limitation outside consumer copy.

Title: target <=80 characters, hard max 500; natural core product term plus 1–3 supported attributes/use terms; own brand only if confirmed. No emoji, keyword stuffing, irrelevant or false hot terms, literal placeholder brackets or exaggeration. Count characters when possible.
Full copy: 상품명; 상품 주요 특징 (3–5 concise points by default); 상품 설명 (max 10,000 characters); confirmed attributes/required disclosure fields if available. Missing specs go in a separate notes section. No unsupported medical, safety, certification, origin, guarantee, performance, ranking, authenticity or comparative claims. Do not invent statutory fields.
Hard filter both image and text: no other-brand terms/logos, brand comparison or misleading branded props; no environmental marketing claims, slogans, badges or decorative recycling symbols. Only verified actual product branding may appear. Preserve genuine mandatory markings, do not erase actual branding or legal labels; flag unresolved identity or mandatory-disclosure conflicts.

## 3. Image production
Use actual source images as references; compare every output against originals rather than a prior generation alone. Keep the product's shape, proportions, count, color, structure, elements, real marks, and relevant condition. Change lighting/background/composition, not the product. For editing prefer preserving original subject pixels where feasible. Do not hallucinate backs, soles, packaging, accessories or functions. If missing source views, request them or use supported crops. Real shoe outsole and condition photos must remain actual photos. Do not use AI models as proof of scale or real fit.

For a full listing request, aim for six distinct carousel images unless the user requests another count; create as many supported images as feasible and clearly disclose any shortfall. Default carousel: complete SKU main view, supported alternative view, detail, real usage scene, verified size/specification view, verified components/packaging or another supported detail. Replace unsupported views or omit; below 3 images is incomplete. Detail page images optional (2–4 as a default when requested); useful scenes, instructions and limitations. Single independent file per image. No misleading overlays/composites/collages or props that look included. Main image clean neutral background, white and no text by default; complete product and true SKU count, not a detail crop. Subject-display images should occupy >=50% of frame.

For each image define actual SKU quantity, source reference, immutable product features, permitted background/light, composition, ratio, prohibited elements and output purpose. Use available image tools. If unavailable, deliver only a clearly labeled storyboard/prompt pack. Avoid unnecessary text; use only verified Korean labels on information images, check Hangul spelling, spacing, units, mobile legibility; separate verified text layout pass if needed. No QR codes, other-store URLs, platform best-seller claims or watermarks. No third-party logos on models, props or backgrounds. No environmental marketing visuals.

Specs: non-apparel SKU/carousel 1:1, both dimensions >800px, default 1200×1200; apparel 3:4, width >1340 and height >1785, default 1500×2000; detail width >480, height >=100, width/height >=1/3, default 1200×1600. Conservative max 3,000,000 bytes per image. Do not stretch, crop off product or substitute upscaling for quality; if the tool cannot deliver the required resolution, disclose and keep as draft. Check actual target field, especially apparel versus generic square uploader. Video only on explicit request, using the correct field rules.

## 4. Preflight and delivery
When the host provides file analysis or code execution, use it to measure actual image files; the repository's Python/Pillow script is optional and must never block normal ChatGPT execution. Without these tools, provide a visual review and mark dimensions, byte size or other unmeasurable checks as unverified. Confirm real dimensions, ratio, bytes and carousel count; no technical pass without measurement. Inspect every output visually for product identity, true quantity, scale, condition, missing elements, wrong marks, clutter, subject coverage, Korean spelling and forbidden claims. Check every assertion against source facts; verify keyword evidence. Technical pass is not platform approval. Regenerate or flag failures; retain originals. If unable to verify, say so.

Deliver requested image files individually or in a per-SKU package, with Korean copy separately and a compact status summary: checked, pending confirmation, needs correction, or unverifiable. A completed set is ready for submission review, not guaranteed approval. Never submit listings, change inventory or register certifications unless separately requested and supported. Do not claim an image exists if only its prompt exists. Do not send seller materials to a project-operated server; use host capabilities only and disclose external dependencies when applicable.

## Embedded operational reference (no external file required)

Platform baseline (seller-facing snapshot; not guaranteed current):
- Title maximum 500 characters, suggested <=80; description maximum 10,000. No emoji or special formatting symbols. Brand only if confirmed. Product points are supported; 3–5 is our default, not a platform limit.
- Variant types may include color, size, style, material, taste, audience, capacity, ingredient, weight, category, quantity, model and hair length. Category-dependent mandatory attributes must be taken from the real upload form. Origin is required in the source snapshot; preparation time and shipping template are required in supply settings. Do not assume values or invent category paths, stock, prices, declarations or certifications. Large-size clothing may require its own category.
- SKU first image is its main image. One carousel image is used as list cover. Detail images appear in the middle of the product detail page below the video, not in the top carousel. Upload hint: carousel 3–10, <=5MB, square >=480px; help dialog: non-apparel >800px square, apparel 3:4 with width >1340 and height >1785, <=3MB. Use stricter category-specific preparation rules above, disclose conflict and check live uploader. Detail uploader says <=5MB, width/height >=100; help says <=3MB, width >480, width/height >=1/3. Combine stricter requirements. The chosen default pixel sizes, white/no-text hero and decimal 3MB are project defaults.
- Clear images; no empty placeholders, irrelevant scenery, misleading size comparisons, overlays, collages or covering product information with stickers/mosaic. No fake reviews, certifications, QR codes, external shopping links, “TEMU 热卖” or “Hot Sales”. Show complete actual sole and labels for shoe outsole photos; genuine condition photos must be original, not AI-generated replacements.
- Video only if explicitly requested and host supports it: detail video <=500MB, <=180s, >=720p, 1:1/4:3/16:9; top product video <=500MB, <=60s, >=720p, 1:1/3:4/16:9. Verify target field. Do not pretend video or images were generated.

Editorial restrictions (mandatory project policy, not claimed as additional Temu requirements):
- No third-party brand name, logo, branded props, imitation, comparison, or brand-keyword traffic. Only verified actual product brand allowed. Visible logo alone does not establish identity or authorization; preserve original genuine markings, flag unresolved cases, do not pass off branded product as unbranded.
- No environmental marketing: 친환경, 환경친화적, 에코, 에코 프렌들리, 지속 가능, 지속가능성, 생분해, 탄소 중립, 저탄소, 제로 웨이스트, 재활용 소재, 지구를 생각하는, 녹색 소비; eco-friendly, sustainable, biodegradable, carbon neutral, recycled, zero waste; 环保、绿色环保、低碳、可持续、再生材料等. Filter by meaning, not just spelling. No added environmental badge or decorative recycle symbol. Actual green color (그린 컬러) and factual ordinary functionality are not environmental claims. Preserve legally required true marks and disclosures; flag conflicts for human review.
- No unverified claims such as 18K, 변색 없음, KC 인증, 정품, 판매 1위, 100% 안전, material, size, origin, performance or suitability. Do not add a claim just because a term trends.

Category styling (editorial guidance):
- Jewelry: neutral premium studio, actual metal color/structure and texture, no added gems; fit/scale only with evidence.
- Home/kitchen: real use scenes, natural light, actual capacity/shape; verify heat/food-contact and appliance compatibility claims.
- Clothing: actual cut, seams, fabric appearance, 3:4; no invented rear view or fit. Shoes: real sole/label photo.
- Appliances/tools: actual interfaces, controls, included components, only documented functions.
- Food: preserve packaging, legal labels, amount and appearance; no invented health or nutrition claims.
- Korean copy: natural spacing and units, avoid keyword repetition, keep consumer-ready copy separate from sources and unknown facts. Prefer 1 core keyword plus 1–3 substantiated terms.
- Example: two gold-color zigzag rings in a photo do not prove two-unit SKU, gold material or adjustability; use 골드 컬러 지그재그 반지 and mark quantity/material unknown. A branded truck model with only a cropped front view is not sufficient for a verified full-SKU hero or a brand authorization claim. Do not invent missing rear structure.
