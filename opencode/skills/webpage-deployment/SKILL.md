---
name: webpage-deployment
description: Full-stack web UI engineering, responsive/accessible frontend design, build optimization, Docker/CI/CD, and cloud deployment verification.
---

# Webpage & Deployment Standard

## 1. Frontend & UI Quality
- Build responsive, mobile-friendly layouts with semantic HTML, keyboard navigation, accessible contrast, and explicit loading/empty/error states.
- Keep state minimal and localized; avoid unnecessary client-side re-renders or oversized bundle imports.
- Never expose server-only secrets (`API_KEY`, DB URLs) in client bundles (`NEXT_PUBLIC_*` / `VITE_*`).

## 2. Deployment & Infra
- Pin runtime/package versions, keep Dockerfiles multi-stage and minimal (`.dockerignore` excluding `node_modules`, `.git`, `.env`), and configure healthcheck endpoints.
- Support environment-variable configuration via `.env.example` without committing `.env`.
- For Vercel / Cloudflare / Netlify / GitHub Actions, verify build output directory, Node version, and route/SPA fallback rules.

## 3. Verification Gate
- Run typecheck + lint + production build (`npm run build`) before declaring ready.
- Start preview/dev server and inspect rendered UI, console errors, and network requests using the `browse` MCP when available.
