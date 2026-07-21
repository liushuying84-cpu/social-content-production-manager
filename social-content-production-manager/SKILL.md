---
name: social-content-production-manager
description: Use when planning, producing, publishing, or reviewing social media content from a content calendar for brands, creators, ecommerce stores, agencies, or internal teams. Trigger for tasks involving social content calendars, asking users for missing brand inputs, platform-specific post titles/captions, bilingual translations, asset folders, AI image/video prompt planning, generated social graphics, publishing status, URLs, CTAs, hashtags, and performance metrics for TikTok/Reels, Instagram, Facebook, Pinterest, LinkedIn, X, YouTube Shorts, or similar platforms.
---

# Social Content Production Manager

## Overview

Use this skill to run an end-to-end social content operation: build or update the content calendar, identify what information the user must provide, produce platform-ready copy and assets, save outputs in organized folders, and record publishing/performance data.

Keep the workflow generic. Do not hard-code one brand, private file path, API key, customer quote, metric, or claim unless the user provides it in the current project.

## Required References

Read only the references needed for the current task:

- `references/intake-checklist.md`: read when starting a new brand, new calendar, or unclear project.
- `references/calendar-schema.md`: read before creating or editing a calendar workbook.
- `references/platform-playbook.md`: read before writing platform-ready title/caption/CTA/hashtags.
- `references/asset-production.md`: read before generating or organizing image/video assets.
- `references/metrics-review.md`: read before recording analytics screenshots or writing performance notes.

If the user asks to create a new blank calendar, run `scripts/init_social_calendar.py`.

## Operating Workflow

1. **Orient**
   - Find the source calendar, asset folders, brand materials, and any existing outputs.
   - If the project has no calendar, create one with `scripts/init_social_calendar.py`.
   - Preserve existing user work. Update the working/enhanced calendar unless the user asks to overwrite the original.

2. **Ask Only For Missing Inputs**
   - Use `references/intake-checklist.md` to identify missing brand facts, product scope, platforms, dates, offers, visual assets, links, and forbidden claims.
   - Ask concise questions only when the answer cannot be inferred safely.
   - For broad work, ask for the next production window first: date range, platform, and priority.

3. **Plan Calendar Rows**
   - Use the schema in `references/calendar-schema.md`.
   - Keep internal planning notes separate from publish-ready copy.
   - Each row should have platform, content pillar, format, title/topic, production status, scheduled time, asset path, publish title, publish caption/description, optional translation, hashtags, CTA, and metrics.

4. **Write Platform-Ready Copy**
   - Use `references/platform-playbook.md`.
   - Provide publish-facing copy in the target audience language.
   - When useful, add a translation column for user review, but keep the publish column clean and ready to copy.
   - Use emojis lightly when appropriate for the platform and brand voice.
   - Avoid absolute or unsupported claims. Prefer "designed to", "helps", "made for", "can", and "may".

5. **Produce Assets**
   - Use `references/asset-production.md`.
   - Put every finished asset in the row's output folder using stable names such as `1.png`, `2.png`, `cover.png`, or `pin.png`.
   - Use real user-provided product images when available. For generic competitor/lifestyle objects, use generated or properly sourced unbranded visuals.
   - Verify image dimensions, readability, and that final assets are actually saved in the project, not only in a temp/generated directory.

6. **Publishing Support**
   - Give the user the exact asset path, title, caption/description, CTA, and hashtags.
   - If the user sends a published link, update status, publish URL, publish time if known, and next action.
   - Never invent URLs or metrics.

7. **Metrics And Review**
   - Use `references/metrics-review.md`.
   - Record post-level analytics on the relevant calendar row.
   - Record account-level snapshots in a separate sheet or section.
   - Add short, actionable review notes: what worked, what did not, what to try next.

## Output Rules

- Prefer direct action: update files, generate assets, and verify results when enough context exists.
- Report the final workbook path and asset folder paths.
- If a social image/video was generated, show or link the final asset when the environment supports it.
- Keep user-facing explanations short; put detailed operational data in the workbook.
- Do not expose secrets. If the user pastes an API key, tell them to rotate it and use an environment variable or secret store.
