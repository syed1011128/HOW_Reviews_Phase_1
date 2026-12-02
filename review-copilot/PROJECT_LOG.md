# PROJECT LOG: HOW Reviews (Banglish F-commerce Review Copilot)

Format: **What** (ki kora holo) | **Why** (keno) | **Functionality** (user ki korte pare) | **Files** | **Status**

## Decisions
- 2026-12-01: Idea select: AI review/feedback analyzer, Banglish F-commerce niche. Why: tomar skills-er sathe fit, competitor kom, niche clear.
- 2026-12-01: Stack: FastAPI + Jinja2 + vanilla HTML/CSS/JS. Why: tomar usual Python-first stack, build step nai.
- 2026-12-01: Product naam = HOW Reviews (age HOW chilo, pore change). Pro price = 39 BDT/month (confirmed).
- 2026-12-01: MVP scope = A (Banglish F-commerce focus) + B (action-first). Competitor spy = v2, multi-channel inbox = v3. Why: solo student 3-4 week-e scope controlled rakhte.

## Log

### 2026-12-01: Planning docs
- **What:** Architecture blueprint ar structured build prompt (8 phase) banano.
- **Why:** Build shuru korar age scope, schema, routes, billing ar AI pipeline lock kora, jeno coding tool-e dile ek-i direction-e kaj hoy.
- **Functionality (planned product):** Paste/CSV upload -> Banglish analysis -> complaint clusters -> weekly top-3 fix list -> Banglish reply drafts -> free/pro plans.
- **Files:** ARCHITECTURE_BLUEPRINT.md, BUILD_PROMPT.md, PROJECT_LOG.md
- **Status:** Done

## Build progress (update after each phase)
| Phase | Name | Status |
|---|---|---|
| 1 | Foundation | Done (2026-12-02) |
| 2 | Auth | Not started |
| 3 | Workspaces and ingestion | Not started |
| 4 | AI pipeline | Not started |
| 5 | Reply drafts | Not started |
| 6 | Dashboard UI | Not started |
| 7 | Plans and billing | Not started |
| 8 | Hardening and deploy | Not started |

### 2026-12-01: Naam ar pricing final
- **What:** Product naam **HOW**, Pro plan **39 BDT/month** (Free = 0). Blueprint, build prompt ar log update kora holo.
- **Why:** Build shuru korar age branding ar monetization lock korte, jate UI copy ar billing phase-e kono guess na thake.
- **Functionality:** Landing/UI-te HOW naam; Pro plan unlock korle 3,000 reviews, 5 workspaces, 500 replies per month.
- **Files:** ARCHITECTURE_BLUEPRINT.md, BUILD_PROMPT.md, PROJECT_LOG.md
- **Status:** Done
- **Note:** 39 BDT-te LLM cost + bKash/Nagad fee-er por margin patla hote pare, tai per-review cost log kora ar price config-driven rakha holo.

### 2026-12-01: Naam HOW Reviews, monthly price confirm
- **What:** Naam HOW theke **HOW Reviews** kora holo. 39 BDT Pro price **monthly** confirmed.
- **Why:** "HOW" naam search-e hariye jay, "Reviews" shobdo add korle product ta ki kore ar discoverability duto-i bhalo hoy.
- **Functionality:** Kono functional change nai, shudhu UI/landing/title-e naam.
- **Files:** ARCHITECTURE_BLUEPRINT.md, BUILD_PROMPT.md, PROJECT_LOG.md
- **Status:** Done

### 2026-12-02: Phase 1 Foundation
- **What:** Project scaffold, env-based config, DB session, 9ta SQLAlchemy model, Alembic setup + initial migration (`33cc6ecdd38c`), `/health` endpoint, 7ta pytest.
- **Why:** Auth, upload ar AI pipeline-er niche ekta stable bhitti dorkar. Schema age-i lock korle porer phase-e table bodlate hobe na. Plan limit/price `.env`-e rakha holo jate billing phase-e hardcode na lage.
- **Functionality:** App boot hoy ar `/health` 200 dey. DB-te users, workspaces, batches, reviews, clusters, action_items, reply_drafts, payments, usage_counters table ache. Ekhono user-facing feature nai (auth Phase 2-e).
- **Design decisions:**
  - SQLite-e foreign key enforcement on (PRAGMA), tai cascade delete (user -> workspace -> batch -> review) dev-e-o production-er moto kaj kore.
  - `payments.txn_id` unique (same bKash txn duibar use thekano), `usage_counters(user_id, period)` unique (ek mashe ek row).
  - Status/tone/plan enum ache `models/enums.py`-te, DB-te string hishebe store hoy (migration-friendly).
  - Alembic `render_as_batch` on SQLite-er jonno, jate pore column alter kora jay.
  - Alembic DB URL `.env` theke ashe, `alembic.ini`-te hardcode na.
- **Verified:** `alembic upgrade head` clean; downgrade -> upgrade roundtrip ok; `alembic check` e schema drift nai; 7 test pass (defaults, unique constraints, cascade, FK enforcement, /health); uvicorn boot kore `/health` 200.
- **Files:** `app/{main,config,db,deps}.py`, `app/models/*` (enums + 9 model), `migrations/env.py`, `migrations/versions/33cc6ecdd38c_initial_schema.py`, `alembic.ini`, `requirements.txt`, `.env.example`, `.gitignore`, `tests/{conftest,test_health,test_models}.py`
- **Status:** Done
- **Next:** Phase 2 (Auth): register/login/logout, session cookie, CSRF, `get_current_user`.

## Open questions
- Kon LLM provider use hobe? **Phase 4 shuru korar age user-ke jiggesh korte hobe** (user bolbe tokhon).
