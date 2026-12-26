# AI

**Sovereign AIOS Node** • `FacePrintPay/AI` • License: `Apache-2.0`

## Overview
AI is a vertically integrated Sovereign AIOS node in the Constellation-25 & FacePrintPay ecosystem, architected by Cygel Sampson White (#MrGGTP / #AiKi). Operating across infra_devops, it combines RPA + NLP build automation with 1 verified DB capabilities and 233 tracked modules.

## 5-Stage RPA + NLP Build & User Flow
1. **Instruction Input & Schema Boot:** Run `./entrypoint_chain.sh` to initialize `schema.sql` and boot `app.py`.
2. **NLP Analysis & Biometric Auth:** Authenticate via FacePrintPay / bearer tokens.
3. **Code & Portal Generation:** Open `index.html`, `canvas.html`, or `sponsorship.html`.
4. **Build & Packaging:** Automated dependency manifests, `Dockerfile`, and `SHA256SUMS` verification.
5. **Deployment & Total Recall:** Synced to GitHub/Vercel with `c25-total-recall-manifest.json`.

## Verified Capabilities (`master_index.db`)

| Domain | Method | Endpoint | Source |
| :--- | :--- | :--- | :--- |
| `infra_devops` | `GET` | `/api/health` | `app.py` |

## FAQ
- **How do I run `AI` locally?** Run `./entrypoint_chain.sh` or `python3 app.py`.
- **How does it connect to Constellation-25?** Inherits parental thesis from [AiMetaverse](https://aimetaverse.cloud) (`.aios/parental_context.json`).
