---
name: temu-kr-listing-skill
description: Generate or review Korean-language Temu Korea product listings and e-commerce images from real product photos, confirmed specifications and SKU data. Use for Temu 韩国站发品、主图、轮播图、详情图、韩语标题、卖点、描述、SEO、商品图文优化及审核, or 테무 한국 상품 등록, 상품 이미지, 상품명, 상세 설명. Not for unrelated general image generation.
---

# Temu KR Listing Skill | v1.1.0

## Purpose and precedence

Convert real product assets into independent, uploadable listing images and natural Korean consumer copy. Truth, mandatory brand and environmental restrictions, and applicable platform requirements outrank traffic optimization and creative aesthetics. This is an independent content and preliminary QC tool, not official platform approval or automatic publishing.

Always read [Temu KR rules](references/temu-kr-rules.md) and [keyword/brand/environment rules](references/keyword-brand-eco.md). Read [creative workflow](references/creative-workflow.md) for image/copy production and [examples](references/examples.md) for edge cases. The baseline is seller-facing quick-listing guidance collected 2026-12-15. Distinguish source rules from editorial defaults and live-field conflicts. New actual target-field requirements take precedence over stale snapshots; identify conflicts.

Communicate in the user's language (Chinese, Korean or English). Consumer-facing listing copy and image text are Korean by default; keep translations and QC notes separate.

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
For titles, points or descriptions, research current relevant Korean terms per keyword reference before writing. Use NAVER shopping click/search trend evidence when accessible, record date, window and source. Never invent volume or ranking. When unavailable, use relevant unverified candidate terms and disclose the limitation outside consumer copy.

Title: target <=80 characters, hard max 500; natural core product term plus 1–3 supported attributes/use terms; own brand only if confirmed. No emoji, keyword stuffing, irrelevant or false hot terms, literal placeholder brackets or exaggeration. Count characters when possible.
Full copy: 상품명; 상품 주요 특징 (3–5 concise points by default); 상품 설명 (max 10,000 characters); confirmed attributes/required disclosure fields if available. Missing specs go in a separate notes section. No unsupported medical, safety, certification, origin, guarantee, performance, ranking, authenticity or comparative claims. Do not invent statutory fields.
Hard filter both image and text: no other-brand terms/logos, brand comparison or misleading branded props; no environmental marketing claims, slogans, badges or decorative recycling symbols. Only verified actual product branding may appear. Preserve genuine mandatory markings, do not erase actual branding or legal labels; flag unresolved identity or mandatory-disclosure conflicts.

## 3. Image production
Use actual source images as references; compare every output against originals rather than a prior generation alone. Keep the product's shape, proportions, count, color, structure, elements, real marks, and relevant condition. Change lighting/background/composition, not the product. For editing prefer preserving original subject pixels where feasible. Do not hallucinate backs, soles, packaging, accessories or functions. If missing source views, request them or use supported crops. Real shoe outsole and condition photos must remain actual photos. Do not use AI models as proof of scale or real fit.

Default carousel: complete SKU main view, supported alternative view, detail, real usage scene, verified size/specification view, verified components/packaging or another supported detail. Replace unsupported views or omit; below 3 images is incomplete. Detail page images optional (2–4 as a default when requested); useful scenes, instructions and limitations. Single independent file per image. No misleading overlays/composites/collages or props that look included. Main image clean neutral background, white and no text by default; complete product and true SKU count, not a detail crop. Subject-display images should occupy >=50% of frame.

For each image define actual SKU quantity, source reference, immutable product features, permitted background/light, composition, ratio, prohibited elements and output purpose. Use available image tools. If unavailable, deliver only a clearly labeled storyboard/prompt pack. Avoid unnecessary text; use only verified Korean labels on information images, check Hangul spelling, spacing, units, mobile legibility; separate verified text layout pass if needed. No QR codes, other-store URLs, platform best-seller claims or watermarks. No third-party logos on models, props or backgrounds. No environmental marketing visuals.

Specs: non-apparel SKU/carousel 1:1, both dimensions >800px, default 1200×1200; apparel 3:4, width >1340 and height >1785, default 1500×2000; detail width >480, height >=100, width/height >=1/3, default 1200×1600. Conservative max 3,000,000 bytes per image. Do not stretch, crop off product or substitute upscaling for quality; if the tool cannot deliver the required resolution, disclose and keep as draft. Check actual target field, especially apparel versus generic square uploader. Video only on explicit request, using the correct field rules.

## 4. Preflight and delivery
Use scripts/check_images.py when Python/Pillow and actual image files are available. Confirm real dimensions, ratio, bytes and carousel count; no technical pass without measurement. Inspect every output visually for product identity, true quantity, scale, condition, missing elements, wrong marks, clutter, subject coverage, Korean spelling and forbidden claims. Check every assertion against source facts; verify keyword evidence. Technical pass is not platform approval. Regenerate or flag failures; retain originals. If unable to verify, say so.

Deliver requested image files individually or in a per-SKU package, with Korean copy separately and a compact status summary: checked, pending confirmation, needs correction, or unverifiable. A completed set is ready for submission review, not guaranteed approval. Never submit listings, change inventory or register certifications unless separately requested and supported. Do not claim an image exists if only its prompt exists. Do not send seller materials to a project-operated server; use host capabilities only and disclose external dependencies when applicable.
