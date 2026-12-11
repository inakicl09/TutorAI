# TutorAI — Progress Notes

See `AGENTS.md` for coding style/conventions. This file tracks what's been
built and the current state of the project, for picking up work later.

## ⚠️ TEMPORARY: dev-only login shortcut

`app.py`'s login screen has a "log in as any user, no password" dropdown
below the normal login/signup form, clearly marked with
`# --- TEMPORARY ---` comments in the code. The user explicitly asked
for this purely for testing different roles quickly, and said to remove
it once the project is finished. **Remove that block (and the
`dev_login_*` translation keys) before any real deployment** — anyone
who opens the app can otherwise log in as anyone, including Admin,
without a password. The public demo on Streamlit Cloud deliberately
*keeps* it (user's choice, see "Hosting"). That's acceptable only because
the hosted database holds nothing but resettable demo accounts. If real
users ever go on the hosted copy, this block must go first.

The **public test site** (second Cloud app, `TUTORAI_PUBLIC_TEST = "1"`,
see "Public test site" below) never shows the block: `app.py` only renders
it when `config.PUBLIC_TEST_MODE` is off. That site holds real testers'
accounts, so the dropdown must never appear there.

The **showcase site** (third Cloud app, `TUTORAI_SHOWCASE = "1"`, see
"Showcase site" below) replaces the single dropdown with three, one per
account type (`render_showcase_role_logins`). That's acceptable only
because it, too, holds nothing but the seeded sample accounts.

## What this is

A Socratic tutoring app for Spanish secondary school students (1º ESO to
2º Bachillerato, Madrid LOMLOE curriculum), backed by the Groq API (cloud,
requires a `GROQ_API_KEY`) with RAG over student-uploaded PDFs (embeddings
run locally, no API key needed for that part), and three account types
(student / teacher / admin) with role-based access.

The project originally ran entirely on a local Ollama model — see "Known
gotcha: hardware constraints on local generation" below, which describes
that era, and the older decisions further down that reference Ollama
(kept for history, not current behavior). It was later fully migrated to
the Groq API (free tier, OpenAI-compatible via the `openai` SDK pointed
at Groq's base URL) so the app works on any machine, not just ones with
Ollama installed. Embeddings for RAG stayed local either way
(`sentence-transformers`, `all-MiniLM-L6-v2`, via `HuggingFaceEmbeddings`
— `OllamaEmbeddings` before the migration) — only chat generation moved
to the cloud. `chat.is_ollama_installed()` was renamed
`is_api_key_configured()` at the same time.

Groq periodically deprecates/renames model IDs (this has already caused
several "Groq isn't working" 404s — `chat.py`'s hardcoded `supported`
list in `get_available_models()` silently falls back to `supported[0]`
if none of its entries are live on the account, so a stale list fails
with `model_not_found` rather than an obvious "outdated model list"
error). If chat calls start 404ing, check `_get_client().models.list()`
against the current `supported`/`CHAT_MODEL_NAME` before assuming
anything else is wrong.

It's shared as a **hosted web app on Streamlit Community Cloud** (see
"Hosting" below), so a recipient just opens a link -- no install, no
`run.sh`, no Groq key of their own. `run.sh` remains the way to run it
locally.

Two interfaces share the same logic:
- `tutorai/app.py` — Streamlit web UI (the main one, has the full
  teacher/admin dashboards).
- `tutorai/tutor.py` — command-line prototype. Students can log in, link
  a teacher by join code, and chat. Teacher/admin accounts just get a
  message pointing them to the web app — building a parallel text UI for
  search/browse/dashboards wasn't worth it for a CLI test harness.

## Architecture

All app code lives in the `tutorai/` package (flat — no sub-packages),
with a `tests/` directory alongside it (see "Testing" below). Modules
import each other with absolute imports, e.g. `from tutorai import db`.

- `config.py` — Groq API settings (`GROQ_API_KEY` loaded from `.env` via
  `python-dotenv`, `GROQ_BASE_URL`), the default chat model name, the
  local embedding model name, file paths, RAG chunk settings, the SQLite
  `DB_PATH`.
- `db.py` — single SQLite database (`data/tutorai.db`, gitignored).
  Tables: `users`, `homerooms`, `classes`, `teaching_assignments`,
  `subject_links`, `chats`, `chat_messages`, and a `tests` table that
  exists but is unused (see "Not yet built"). `init_db()` is safe to call
  every startup, and migrates older databases (adds `created_at` to
  `chat_messages`; renames the old grade-only `classes` table to
  `homerooms` and creates the new `classes` table; adds
  `users.homeroom_id` and copies it from the old `class_id`, which is
  left in place unused rather than risking an unsupported DROP COLUMN).
- Two distinct "class" concepts, on purpose (the first design only had
  the second one, then got corrected mid-build):
  - `classes.py` — a class is one teacher's group for one grade+subject
    (e.g. "Matemáticas - 3º ESO" taught by profesor_lopez). A student is
    "in" a class once linked to that teacher for that grade+subject —
    there's no separate enrollment table, since `subject_links` already
    describes that relationship. `get_or_create_class` is called from
    `users.add_teaching_assignment`; `sync_with_teaching_assignments()`
    backfills classes for assignments that predate this table, called
    right after `db.init_db()` in every entry point.
  - `homerooms.py` — a homeroom is a grade-level administrative group
    capped at `MAX_STUDENTS_PER_HOMEROOM` (30), e.g. "1º ESO - A" then
    "1º ESO - B" once "A" is full. Unrelated to subjects/teachers. Every
    student belongs to exactly one, assigned by `assign_homeroom` inside
    `users.create_student`. `backfill_homerooms()` places any student
    missing one, called right after `db.init_db()` in every entry point.
- `users.py` — signup/login plus the role system, all on top of `db.py`:
  - `create_student(username, password, grade)` (auto-assigned to a
    homeroom) / `create_teacher(...)` (returns a join code) /
    `create_admin(...)` (used only by `create_admin.py`, not exposed in
    any signup form).
  - Teachers declare `(grade, subject)` pairs they teach via
    `add_teaching_assignment` (also creates the matching class).
  - Students get access to a `(grade, subject)` only through
    `link_student_to_teacher`, which checks both that the teacher
    actually teaches it AND that the grade is the student's own grade or
    exactly one grade below (`allowed_link_grades`) — never further. This
    is what lets a student retake a subject at a lower grade, without
    letting their subjects span the whole curriculum. `seed_test_data.py`
    has a `fix_invalid_subject_links()` cleanup pass for links created
    before this rule existed.
  - `find_teachers` (search by username, alphabetical), `list_all_users`
    (search by username, alphabetical, optional role filter, no password
    data), `find_teacher_by_join_code` (the other linking path), and
    `unlink_student_from_teacher` (the inverse of linking).
  - Logins are verified against a PBKDF2 hash (`hashlib.pbkdf2_hmac` +
    a random per-user salt via `secrets.token_hex`, both stdlib) — that
    hash is never reversed. Separately, `crypto.py` stores each password
    in a *reversibly encrypted* form too, purely so `get_plaintext_password`
    can give the admin dashboard a "view password" feature — see the
    security note below.
- `create_admin.py` — one-time setup script you run yourself
  (`python3 -m tutorai.create_admin`). Uses `getpass` so the password is
  never typed into chat or shell history. No other way to create an
  admin account exists.
- `subjects.py` — official grade → subject list (39 distinct subjects
  across 6 grades, from the Madrid LOMLOE curriculum).
- `prompts.py` — builds each system prompt from three pieces: a
  subject-specific focus (`SUBJECT_FOCUS`, one entry per distinct subject),
  a grade difficulty calibration (`GRADE_INSTRUCTIONS`, one per grade), and
  a response-language instruction (`LANGUAGE_INSTRUCTIONS`). This avoids
  hand-writing ~70 near-duplicate prompts for every grade+subject pair.
  `COMMON_RULES` holds the Socratic behavior itself, including the
  progressive-hint ladder (see the decision note below): question first,
  then the missing fact/formula/rule, then one worked step -- never the
  final answer.
- `translations.py` — UI strings in Spanish/English for both `app.py` and
  `tutor.py`. Subject and grade names are NOT translated (they're official
  curriculum names, shown as-is regardless of UI language).
- `rag.py` — PDF ingestion (chunk + embed locally with
  `sentence-transformers`, `all-MiniLM-L6-v2`, via `HuggingFaceEmbeddings`
  — no API key or Ollama involved) and retrieval, persisted in chromaDB at
  `data/chroma_db`. Takes an optional `collection_name`: student course
  material uses the default collection, teacher exam material uses a
  separate one (`TEACHER_MATERIALS_COLLECTION`), so the two can never
  mix. `retrieve_relevant_chunks` checks the collection's document count
  first and returns `[]` immediately if it's empty, skipping the
  embedding model load entirely rather than paying for it on every
  RAG-less chat message.
- `chat.py` — a single shared `openai.OpenAI` client pointed at Groq's
  base URL (created lazily, since constructing it raises immediately if
  `GROQ_API_KEY` is missing — importing `tutorai.chat` must not crash in
  environments with no key set, like pytest). `_call_groq_chat` strips
  every message down to `role`/`content` before sending (Groq 400s on
  extra fields chat_storage rows carry, e.g. `created_at`); `ask_tutor`,
  `ask_assistant`, `ask_logos_with_material`, `summarize_chat`, and
  `generate_structured_test` all funnel through it.
  Every reply also passes through `_use_dollar_math`, which rewrites the
  `\[ ... \]` / `\( ... \)` LaTeX delimiters the models like to emit into
  the `$$ ... $$` / `$ ... $` form Streamlit's markdown actually renders
  (`st.markdown` supports only dollar signs) -- asking for dollars in the
  prompt helps but isn't reliable, and a hint whose formula renders as
  raw backslashes is worse than no hint.
  `is_api_key_configured()` (renamed from the Ollama-era
  `is_ollama_installed()`) just checks whether `config.GROQ_API_KEY` is
  set. `get_available_models()` calls Groq's `models.list()` and
  intersects it against a hardcoded `supported` list (only chat-capable
  models this app is designed for — Groq's account also serves Whisper/
  Orpheus speech models and a prompt-guard classifier, none of which work
  through `chat.completions`), falling back to `supported[0]` if the
  account has none of them. `tutor.py` now imports `chat` directly rather
  than duplicating any check itself.
- `chat_storage.py` — `create_chat(..., mode=None)` inserts a chat + its
  system message (`mode` is "draft"/"analyze" for Logos chats, NULL
  otherwise), `add_message(chat_id, role, content)` appends one message,
  `load_chats(username)` rebuilds full history per chat (`mode` included),
  `update_system_prompt(chat_id, system_prompt)` rewrites the stored
  position-0 system message (called from the student *Chat* screen on
  every open, so edits to `prompts.py` reach chats that already exist --
  otherwise a chat would keep forever the rules from the day it was
  created),
  `delete_chat(chat_id, username)` erases one chat and its messages
  (returns False, changing nothing, if the chat isn't that username's --
  the only ownership check, since no screen ever shows another user's
  chat id in a delete button). All SQLite, all on `db.py`. Reused as-is for both Socrates (student)
  and Logos (teacher) conversations -- the schema doesn't care which
  role owns a chat, so no changes were needed to support Logos.
- `exams.py` — `save_test`/`list_tests_for_teacher`/`delete_test` on the
  `tests` table (now has a `content` column, migrated in `db.py`).
  Deliberately not named `tests.py`, so it doesn't read like the
  project's pytest suite (`tests/`, no `__init__.py`, just a sibling
  directory -- not an actual import collision, but a human-confusion one).
  `submit_test` writes one row per question to `submission_answers`
  (test_id, student_username, question_id, selected_option) alongside
  the existing `test_submissions` total-score row, so
  `get_submission_review(test_id, student_username)` can hand a teacher
  the full per-question breakdown (question text/options, the student's
  selected option, the correct one) instead of just a score.
  `delete_test` cleans up `submission_answers` too.
- `sessions.py` — persistent logins. `create_session(username)` makes a
  random token (`secrets.token_urlsafe`) and stores it in a `sessions`
  table; `get_username_for_token`/`delete_session`/
  `delete_sessions_for_user` round it out. The token lives in the
  browser's URL via `st.query_params["session"]` (see `app.py`'s
  `log_in_as`/`log_out` helpers), so restarting the Streamlit server --
  which wipes `st.session_state` -- doesn't log anyone out: on the next
  run, `app.py` checks the URL for a token and resolves it back to a
  username before showing the login screen. `users.delete_user` cleans
  up a deleted account's sessions too.
- `artemis_actions.py` — the admin actions Artemis (the admin-facing
  assistant) is allowed to propose, and the machinery to parse and run
  them safely. `ABILITIES` is a fixed list (name, description, params)
  -- never more than what the regular admin dashboard can already do,
  and no admin-account creation -- rendered as text two ways:
  `build_abilities_reference()` (baked into Artemis's system prompt by
  `prompts.build_artemis_system_prompt`, and also shown to the human
  admin in `app.py`'s "What can Artemis do?" expander) and
  `build_action_format_instructions()` (the strict
  `ACTION: name\nPARAM_x: value\nEND_ACTION` format Artemis must use to
  propose one). `parse_proposed_action` regex-parses that format out of
  a reply; `execute_action` is the only thing that actually runs one,
  called from `app.py` only after the admin clicks a confirm button --
  Artemis can propose an action, never execute one itself. Refuses to
  let Artemis delete the currently-logged-in admin's own account.
- `app.py` — login/signup gate (role choice: student or teacher; no admin
  signup path). Once logged in, the sidebar (below the logged-in-as/logout
  controls) has a `st.radio` screen picker, `SCREENS_BY_ROLE`, so each
  role's dashboard is several sidebar-navigable screens instead of one
  long scrolling page. The persona name (`config.ASSISTANT_NAMES[role]`)
  is always the page title regardless of which screen is active.
  - **student** (Socrates): *Main menu* (welcome, grade, homeroom,
    linked-classes/chats-started stats), *Chat* ("➕ Nuevo chat" first,
    THEN pick the subject from one button per linked grade+subject;
    created directly with a single subject. With no chat yet, a "👇
    Empieza aquí" line sits right above an amber, pulsing button
    (`HIGHLIGHT_BUTTON_CSS`). A beta tester found the old order, subject
    dropdown then "Crear chat", unintuitive, since AI chat apps make the
    chat for you. Then switch chats in a numbered radio, model picker.
    The **goal + question box**: the student's study goal (`goals.py`,
    per student+grade+subject) and `st.chat_input` share one bordered
    container (`key="ask_box"`), so the input renders inline right under
    "🎯 Tu objetivo: …" (edited through a "✏️" `st.popover`). Its
    placeholder becomes "…para avanzar en tu objetivo…" once a goal is
    set. The goal is also passed to `prompts.build_system_prompt(...,
    goal=)` on every open, so Socrates steers toward it; before, it was a
    collapsed expander the AI never saw. The user asked for the two to
    feel connected. Then the
    conversation itself — each message saved immediately via
    `chat_storage`, plus a delete-with-confirm button for the open chat,
    the shared `render_delete_chat_controls` helper in `app.py`, and a
    "💡 Estoy atascado, dame una pista" button that makes Socrates hand
    over the missing fact/formula/rule instead of yet another question),
    *Link teacher* (search by username or join code),
    *Material* (PDF upload for RAG), *Exámenes* (every published test
    for a class they're linked to: "Start test" renders the multiple-
    choice questions with radio buttons, "Submit" grades immediately via
    `exams.submit_test` and shows the score; one attempt per student per
    test, enforced by a UNIQUE constraint on `test_submissions`. Already-
    completed tests just show the stored score instead of the form),
    *Tarjetas* (flashcards): one auto-created per wrong answer at
    submission time (`exams.submit_test`, no LLM involved -- just the
    question text + the correct option's text), with a reveal-then-"Got
    it" flow that deletes the card once the student feels confident.
  - **teacher** (Logos): *Main menu* (welcome, join code, classes-taught/
    students-linked/tests-saved stats), *Supervise students* (read-only
    view of every linked student's chats, with message-count and
    last-active per student), *My classes* (add/list `(grade, subject)`
    teaching assignments), *Logos* (sidebar tab; was "Tests" until the
    user pointed out it should say the assistant's name):
    - A PDF uploader for exam material (own chromaDB collection,
      `rag.TEACHER_MATERIALS_COLLECTION`, kept separate from students'
      course material so exam content can never leak into a student's
      tutoring session). Worded with `prompts.build_material_context_prompt`
      (not `build_context_prompt`, which says "the student's course
      documents" -- wrong framing for a teacher's own material).
    - An open-ended chat with a mode switch when starting a new one:
      "Draft a test" (`prompts.build_logos_system_prompt`, then an
      auto-sent opening message via `chat.ask_logos_with_material` so
      the teacher sees a generated exam immediately instead of an empty
      chat) or "Analyze student struggles" (`build_class_activity_summary`
      gathers the linked students' chat history for that class, baked
      into `prompts.build_logos_analysis_prompt`, opening message via
      plain `chat.ask_assistant`). Each chat's `mode` ("draft"/"analyze")
      is persisted on the `chats` row and checked on every later message
      too, so an "analyze" chat never mixes in exam-material RAG context
      meant only for drafting, and a "draft" chat keeps using it.
      "Save as test" persists the latest reply as freeform text via
      `exams.save_test` -- good for printing, not completable by
      students.
    - A separate "Generate a test for your students" flow: pick a class
      and a question count, `chat.generate_structured_test` makes a
      *one-shot* call (not part of the chat above) using
      `prompts.build_structured_test_prompt`, a strict QUESTION/A-D/CORRECT
      format with a literal `###` separator between questions, parsed by
      `exams.parse_structured_test` (regex-based, tolerant of stray
      whitespace; returns whatever it can find, since a small local
      model doesn't always comply perfectly -- the UI shows "N of M
      parsed" so the teacher can just regenerate if too few came back).
      The parsed preview can then be published (`exams.publish_test`),
      which creates `test_questions` rows and makes the test visible to
      every student linked to that teacher for that grade+subject.
      Published tests are listed with live submission counts/scores, each
      submission expandable into a per-question review (✅/❌ per
      question, the student's chosen option, and the correct one shown
      only when they got it wrong) via `exams.get_submission_review`.
  - **admin** (Artemis): *Main menu* (total students/teachers/classes/
    homerooms stats), *Add user* (student or teacher), *Teachers* menu
    (filter by grade, search by username), *Students* menu (filter by
    grade, filter by class, search by username — filters apply together
    with AND logic), and *Artemis* (a single persistent chat, no RAG, no
    grade/subject — `prompts.build_artemis_system_prompt` /
    `chat.ask_assistant`; the chats table needs a non-null grade/subject
    so this uses the sentinel values `"Admin"`/`"Artemis"`, set once in
    `app.py`). Artemis is reached through its own sidebar button below a
    divider, deliberately *not* one more option in the management
    radio above it — it's a different kind of feature (an assistant
    that can act on the admin's behalf) from the CRUD screens, and the
    nav code keeps `st.session_state.admin_screen` separate from that
    radio's own widget state, switching out of Artemis mode only via the
    radio's `on_change` (comparing the radio's return value against the
    current screen on every rerun doesn't work, since a widget the user
    didn't touch this run still returns its last-remembered value, which
    would otherwise silently kick the admin back to a management screen
    on the very next rerun — e.g. the moment they send an Artemis chat
    message). Artemis can also perform admin actions (see
    `artemis_actions.py`): its system prompt is given the full list of
    admin abilities (create/delete a user, reset a password, add a
    teaching assignment, link/unlink a student, regenerate a join code —
    deliberately never more than what the regular admin UI can already
    do, and never account creation for another admin) plus the exact
    `ACTION: .../END_ACTION` text format to request one in. `app.py`
    parses that format out of its reply (`artemis_actions.parse_proposed_action`)
    and runs it immediately via `artemis_actions.execute_action`,
    appending the result (success or failure) as Artemis's own follow-up
    chat message -- no separate confirm step, per the user's explicit
    ask ("it needs to be so I can ask the AI to do it and it can do it,
    not just that it tells me how to do it"). The only safeguard left is
    `execute_action` refusing to let Artemis delete the currently-logged-in
    admin's own account. The same abilities list is shown to the admin
    too, in an in-page "What can Artemis do?" expander, so it's not just
    hidden context the model has access to. Teacher/student entries show
    full teaching/link
    lists (with per-link remove buttons and an admin-initiated link
    form), the actual password (see the security note below), plus
    shared password-change and delete-with-confirm controls
    (`render_change_password_and_delete`, used by both menus). Deleting
    a user cascades: their chats+messages, teaching assignments, classes
    they teach, and subject_links in either direction all get cleaned
    up (`users.delete_user`). Can't delete your own logged-in account.
    Admin accounts themselves still can't be created from the UI — only
    via `create_admin.py`, per the "limited to myself" requirement.
- `run.sh` — creates `.venv` and installs `requirements.txt` on first run,
  then launches `python -m streamlit run tutorai/app.py --server.headless
  true`. Using `python -m streamlit` (not the bare `streamlit` command)
  is what puts the repo root on `sys.path` so `tutorai/app.py`'s
  `from tutorai import ...` imports resolve.
- `streamlit_app.py` (repo root) — the hosted entry point. Streamlit Cloud
  can only start apps with the bare `streamlit run <file>`, which puts
  just that file's folder on `sys.path`, so pointing it at
  `tutorai/app.py` would break every package import. This root-level file
  makes the repo root the script folder and runs the real app with
  `runpy.run_module("tutorai.app", run_name="__main__")`. It must be
  `run_module`, not `import tutorai.app`: Streamlit re-executes the main
  script on every click, and a plain import only runs the module once.
- `persistence.py` — Supabase Storage backup/restore of the SQLite file
  for the public test site; a no-op unless the Supabase secrets are set.
  See "Public test site".
- `project_end.py` — deletes every test-site tester's data on
  `config.PROJECT_END_DATE` and closes the site; also the CLI behind the
  daily GitHub Actions workflow. See "Public test site".
- `seed_test_data.py` — besides the manual `python -m tutorai.seed_test_data`
  script, it holds `seed_demo_if_empty()`, which `app.py` calls on startup
  (inside `@st.cache_resource`, so once per server process). On an empty
  database it creates `admin_demo` plus the 10 test teachers and 120 test
  students (all password `"1234"`), and gives every student one chat per
  linked subject: 2–3 different canned, subject-specific questions with
  Socratic replies, from `_EXCHANGES_BY_SUBJECT`, with no LLM calls. It
  seeds `random` with `DEMO_RANDOM_SEED` first, so every boot produces the
  identical dataset (verified by diffing two fresh seeds). Takes ~10 s on
  this Mac. With any existing account it does nothing, so local databases
  are never touched.

## Hosting (Streamlit Community Cloud)

The user wanted to email TutorAI to someone who could open it like an app,
see the login immediately, never touch code or `run.sh`, and have it
available at all times. Hosting won over the alternatives:
- **A packaged desktop app** (PyInstaller) was rejected. The venv is
  1.1 GB, torch alone 339 MB, needed for local RAG embeddings, so it's far
  over email attachment limits. Unsigned Mac apps are blocked by
  Gatekeeper, a Windows build can't be made from this Mac, and
  Streamlit+PyInstaller is fragile.
- **Sending the code** was rejected because the recipient would need
  Python, a terminal, a ~1 GB install, and their own Groq key.

Setup and behavior:
- **Deploy settings**: repo `inakicl09/TutorAI` (private), branch `main`,
  main file `streamlit_app.py`, Python 3.11, and the secret
  `GROQ_API_KEY = "..."` in the app's Secrets box. Root-level Streamlit
  secrets are also exposed as environment variables, so `config.py`'s
  `os.environ.get("GROQ_API_KEY")` works there unchanged. The key never
  goes in the repo or the email. Every push to `main` redeploys. These are
  the full demo's settings; the second app (public test site) is
  described in its own section below.
- **User's explicit choices** (asked 2026-10-04):
  - The link is public.
  - The TEMPORARY dev "log in as any user" dropdown stays on the hosted
    copy too.
  - Data resetting on restart is acceptable.

  Consequence they accepted: anyone with the link can enter as
  `admin_demo` without a password and spend the Groq free-tier quota. The
  hosted database only ever holds `seed_demo_if_empty`'s demo accounts,
  never real data.
- **The full demo's database is not persistent** (the public test site's
  is, through `persistence.py`; see "Public test site"). Cloud's filesystem
  is wiped on every restart, and apps sleep after ~12 h without visitors. The next visitor
  clicks "wake up", waits about a minute (build cache plus ~10–40 s of
  seeding), and gets the identical fresh demo data again. Anything a
  visitor creates (accounts, chats, tests) is lost at the next restart.
  For the test site, persistence was solved without touching the queries:
  the SQLite file is backed up to and restored from Supabase Storage.
- **`requirements.txt` starts with
  `--extra-index-url https://download.pytorch.org/whl/cpu`.** Without it,
  Linux resolves `sentence-transformers` → torch with 15 `nvidia-*` CUDA
  packages plus `triton` (~2.5 GB), which breaks Cloud's build. With it,
  torch resolves to `+cpu` and no NVIDIA packages. Checked with
  `uv pip compile --python-platform x86_64-manylinux_2_28 --python-version
  3.11`. The Mac resolution (torch 2.8.0 on Python 3.9) is unaffected.
- **Memory**: Cloud's RAM is limited. The embedding model only loads on a
  PDF upload or a search over uploaded PDFs (see `rag.py`'s
  empty-collection shortcut), so that is the feature most likely to hit
  the limit.
- **How the deploy path was verified locally**: the real server was
  started from a clean copy exactly as Cloud runs it (bare
  `streamlit run streamlit_app.py`, no `PYTHONPATH`, no `.env`, empty
  `data/`). A real session was then driven over Streamlit's websocket
  (`/_stcore/stream`, `BackMsg.rerun_script`, reading `ForwardMsg`
  deltas). It showed the seeding spinner, then the login form and dev
  dropdown, and the database ended up with 131 accounts and 611 chats.
  Headless Chrome screenshots were useless for this, because they capture
  before Streamlit's websocket paints anything and leave the page blank.

## Public test site (second Streamlit Cloud app)

Added 2026-11-24. The user wanted to send TutorAI to many testers, who give
feedback in a separate Google Form, while keeping the full demo above as it
is. Both apps deploy from the same repo/branch (`main`). The test one uses
`streamlit_app_prueba.py`, an identical copy of `streamlit_app.py`.
Community Cloud refuses a second app with the same repo + branch + main
file and silently opens the existing one instead, which the user hit on
their first try. Otherwise the test site differs only through its Secrets:
`TUTORAI_PUBLIC_TEST = "1"`, `ADMIN_PASSWORD`, `TEACHER_PASSWORD`,
`SECRET_KEY`, `FEEDBACK_FORM_URL`, `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`,
`SUPABASE_BUCKET`, plus the optional `RESEARCH_CONTACT` and
`PROJECT_END_DATE` (default `2027-06-30`). They're read in `config.py`, and
the full demo sets none of them. The setup guide for the user is in
`README.md`. The user's own ready-to-paste copy of these secrets is
`~/Desktop/TutorAI-secretos-sitio-de-prueba.toml`, outside the repo; never
commit it. The test site's link is `socratictutordemo-prueba.streamlit.app`,
and the full demo's is `socratictutordemo.streamlit.app`.

**Updating a hosted app in place**: a git push makes Cloud re-run the
script **without** restarting the process. Anything inside
`@st.cache_resource` (e.g. `prepare_demo_data`) does **not** re-run
unless that function's own source changes. Startup work that must reach
an already-running site belongs outside the cache: for example,
`forget_all_encrypted_passwords()` on every page load. This was found when
a live check showed old password copies surviving a push.

- **Backup of the pre-change site**:
  - The git tag `full-demo-2026-11-24` and branch `backup/full-demo` (both
    pushed) mark commit `97179b2`.
  - A local zip `~/Desktop/TutorAI-backup-2026-11-24.zip` holds the project
    without `.venv`, including the gitignored `data/` and `.env`.
- **Signup** (two steps; the user wanted an uncluttered first page):
  - "Crear cuenta" is the default radio option, and only students can sign
    up.
  - Step 1 (`render_public_test_signup_step1`) asks only for a username
    and password. "Continuar →" checks that both are filled in and the
    name is free, then keeps them in `st.session_state.pending_signup`.
    Nothing is saved yet.
  - Step 2 (`render_public_test_signup_step2`) replaces the whole login
    form: grade only, privacy notice and both consent boxes. Only
    "Crear cuenta" there creates the account, all at once, then deletes
    `pending_signup` (so the password isn't kept). An abandoned signup
    leaves nothing behind, and consent always comes before any data is
    stored. "← Volver" returns to step 1 keeping the username (via
    `signup_prefill_username` → the `auth_username` input key), not the
    password.
  - No subject picking: `users.create_public_test_student` links the
    student to the shared teacher for **every** subject of their grade,
    after validating consent, grade and name before creating anything.
    The *Chat* screen's "➕ Nuevo chat" lists every subject of the
    grade. This also covers testers who signed up under the old 1–3 pick;
    their missing link is added when they open a chat in that subject, so
    the teacher's Supervise view still sees them. History: 2–3 subjects at
    first (the user's original ask), then 1–3, then dropped. The user
    wanted any subject of the grade available when starting a chat.
- **Shared teacher**: `seed_test_data.ensure_all_subjects_teacher()` keeps
  `profesor_tutorai` teaching every `(grade, subject)` in `subjects.py`
  (104 classes). `ensure_public_test_accounts()` also creates `admin` if
  `ADMIN_PASSWORD` is set. Both run at startup instead of
  `seed_demo_if_empty`, so the test site has no fake users. Both are
  idempotent, and existing passwords are never changed.
- **Hidden screens** (`HIDDEN_IN_PUBLIC_TEST` in `app.py`). Students
  only see *Main menu* and *Chat*. The user wanted the test site to be
  about trying the AI: Exercises, Notes, My progress, Tests and
  Flashcards are hidden too, and so is the chat's "Save note" button,
  since nothing would list those notes. Beyond those, it hides:
  - The student's *Link teacher* screen. There's one teacher, and subjects
    are picked at signup.
  - *Material*. The student RAG collection is shared by every student, so
    one tester's PDF would leak into everyone's chats.
- **How-it-works guide** (`how_it_works_*` keys in `translations.py`,
  test site only). It also tells testers the organizer can read their
  chats.
  - **Before login**: the very first thing on the page, above the intro
    box and the signup form, as an expander labelled "👉 ¿Primera vez
    aquí? Lee cómo funciona…" (`render_highlighted_how_it_works`).
  - **After login**: the same highlighted expander at the top of the
    student's *Main menu*, with a "💬 Ir al chat con Socrates" quick-nav
    button. A plain copy also stays in the sidebar.
  - The highlight is scoped CSS: an amber border (thicker on the left),
    a tint, and bold, larger text. It **pulses until opened**
    (`details:not([open])`: Streamlit sets the native `open` attribute,
    checked in its 1.50 bundle), then goes still. The user wanted
    attention drawn to it without making it mandatory. No motion under
    `prefers-reduced-motion`. The CSS targets
    `.st-key-how_it_works_highlight [data-testid="stExpander"] details`,
    which was checked against Streamlit 1.50's bundle (`details`/`summary`
    elements). Headless-Chrome screenshots stay blank, so it can't be
    verified visually from here.
  - It's in the main page, not only the sidebar, because phones hide the
    sidebar.
- **Feedback form**: `render_feedback_link()` shows a box on the login
  page and in every role's sidebar.
  - The box is the keyed container `feedback_highlight`, styled by
    `FEEDBACK_HIGHLIGHT_CSS`: the same amber look and pulse as the guide.
    It holds the `feedback_caption` note ("⭐ Muy importante para el
    proyecto…") and a full-width amber `st.link_button` labelled "📝
    Rellenar formulario", linking to `FEEDBACK_FORM_URL`.
  - The user renamed it from "Danos tu opinión" and asked to stress that
    the form matters for their research.
  - The button CSS targets `[data-testid^="stBaseLinkButton"]` with
    `!important`, checked against Streamlit 1.50's bundle.
- **Persistence** (`persistence.py`): the user explicitly wanted testers'
  accounts to survive restarts. The SQLite file is restored from Supabase
  Storage (free plan) before `db.init_db()`, and uploaded by a background
  thread (sqlite3 backup API) every ~15 s when it has changed, plus an hourly
  `snapshots/` copy, a `flush_now()` after each signup, and an `atexit`
  flush.
  - Chosen over moving to Postgres because every query stays SQLite.
  - Safety rule: uploads turn on only after a successful restore or a
    definite "no backup yet" (404, or Supabase's 400 + `not_found`). Any
    other failure leaves uploads off for that process, with the error shown
    on the admin main menu, so an empty DB can never overwrite the backup.
  - A `data/tutorai.db.backup-ok` marker tells a process restarted in the
    same container that its local copy is trusted.
  - **Automatic reconnection** (`retry_restore_if_needed`, called on every
    page load in `app.py`). This was added 2026-12-11 after the free
    Supabase project paused for inactivity. The test site then restarted
    during the pause: the restore got HTTP 544, the site ran with 0
    students and saved nothing until the user rebooted it.
    - After a failed startup restore, page loads retry at most every
      `RESTORE_RETRY_INTERVAL_SECONDS` (60).
    - The backup is loaded only if the local DB file's signature is
      unchanged since the first page load after startup
      (`_offline_baseline`), i.e. nobody signed up, chatted or logged in
      meanwhile.
    - Otherwise it returns "conflict": uploads stay off, retrying stops, and
      the admin sees a message asking for a manual Reboot. Neither side's
      data is overwritten.
    - Simulated end to end against a fake Supabase that goes from 544 to up:
      the site goes from 0 students plus a warning to 25 students with
      backups on, at the next page load.
  - Accepts both Supabase key styles: `sb_secret_...` goes in the `apikey`
    header only, and the legacy JWT `service_role` key also goes as a
    Bearer token.
  - Known limit: an abrupt kill loses up to ~15 s. Chroma isn't backed up,
    which is fine since *Material* is hidden.
  - `crypto.py` uses the `SECRET_KEY` setting if present. Otherwise a
    restored DB's encrypted passwords would be undecryptable, because the
    key file is wiped too. `decrypt_password` now returns None on a key
    mismatch instead of crashing the admin screens.
- **Groq free-tier capacity** (the user's rule: the project must stay 100%
  free; never upgrade or pay for anything, and don't pool several free
  accounts, since Groq's terms forbid evading limits):
  - `chat._call_groq_chat` retries a `RateLimitError` on the other
    `RATE_LIMIT_FALLBACK_MODELS` entry (gpt-oss-120b ↔ gpt-oss-20b; limits
    are per model).
  - In test mode only the last `PUBLIC_TEST_MAX_HISTORY_MESSAGES` (20)
    non-system messages are sent.
  - `chat.describe_error` shows a "wait a minute" message on rate limits.
- **Chat fixes** (apply to both sites):
  - Sidebar quick-nav (`pending_screen_id`, e.g. "Ir al chat" and the
    teacher's main-menu shortcuts) used to pass the target as the radio's
    `index=`. A changing index gives the widget a new identity, so the
    **next** click anywhere bounced back to Main menu. It now writes
    `st.session_state["screen_nav"]` before the radio is drawn, with no
    `index`. It also writes the current choice back on every run, and
    remaps it via `current_screen_id` after a language change, because
    translated labels likewise make Streamlit see a new widget.
  - The chat-picker radio (`key="chat_picker"`) works the same way. Code
    that selects a chat itself (creating one, opening an exercise) sets
    `chat_picker_sync`. A first attempt keyed the radio by the active
    chat, which swallowed the next click when switching back.
  - `ask_tutor`/`ask_assistant`/`ask_logos_with_material` only append to
    the history after a successful call, so a failed one (e.g. a rate
    limit) leaves no unanswered message behind.
  - The student *Chat* screen calls `st.rerun()` right after saving a
    reply. Its controls, including the hint button, are drawn above the
    chat input from the history as it was before the new message. Without
    the rerun, the hint button was missing after a new chat's first reply,
    and otherwise sat above the newest reply. The user asked for it to be
    available right after every reply. In AppTest, the run that follows
    that rerun can show a stale extra bubble; a fresh load shows the
    correct messages.

## Showcase site (third Streamlit Cloud app)

Added 2026-12-11. The user wanted to show every TutorAI capability to a
teacher, on a copy with the full demo's data that she can freely change,
kept separate from the original. Main file `streamlit_app_showcase.py`
(another identical entry file, for the same Cloud reason as above);
secrets `TUTORAI_SHOWCASE = "1"`, `GROQ_API_KEY`, `SECRET_KEY` and the
test site's `SUPABASE_*`. The ready-to-paste copy is
`~/Desktop/TutorAI-secretos-demo-profesora.toml`; never commit it.
`config.SHOWCASE_MODE` is never on together with `PUBLIC_TEST_MODE`.

- **Data**: the same `seed_demo_if_empty` dataset as the full demo, with
  every screen of every role available. On top of it, the showcase-only
  `example_exams.seed_example_exams` gives each sample teacher 2
  hand-written, 5-question multiple-choice exams (`EXAMPLE_EXAMS`, keyed
  by subject; 14 subjects) on their biggest classes that have one. About
  70% of each class has already submitted, through the normal
  `exams.submit_test`, with a per-student "ability", so scores vary and
  flashcards exist. On the real sample data that's 20 exams, 190
  submissions and 377 flashcards. It's seeded deterministically with
  `random.Random` per class, and idempotent. It's called from
  `prepare_demo_data` for `sample_teacher_usernames()` only, so teachers
  the visitor creates never get surprise exams. The user asked for
  example exams per teacher. Students already had example chats (one per
  linked subject).
- **Separate and persistent**: `persistence.py` prefixes every object
  with `config.BACKUP_PREFIX` (`"showcase/"` here, `""` on the test
  site). Sharing the test site's bucket therefore can never mix the sites;
  the test site's backups hold real testers. `project_end` lists only the
  root and `snapshots/`, so the 2027-06-30 wipe leaves `showcase/` alone.
  With Supabase unreachable (e.g. the free project paused), the showcase
  still opens with fresh seeded data and simply doesn't save; this was
  simulated.
- **Login page**: the highlighted `showcase_guide_body` (what TutorAI is,
  the three roles and assistants, how to log in, a 10-minute tour), then
  `render_showcase_role_logins`: three bordered columns 🎓 Alumnos
  (shown as "username · grade"), 🧑‍🏫 Profesores and 🛡️ Administrador,
  each with its own "Entrar" button. The normal password login/signup
  form follows. The old single dev dropdown is not shown here.
- **After login**: a role guide (`showcase_role_guide_{student,teacher,admin}`)
  highlighted at the top of that role's *Main menu*, plus a plain copy in
  the sidebar. `render_highlighted_how_it_works(cta, body)` now takes
  the texts to show.
- **"(modelo de IA)" / "(AI model)" labels** (the user's ask, so the
  visiting teacher doesn't take the assistants for people), showcase
  only:
  - after the first mention of Socrates, Logos and Artemis in each
    showcase guide (guarded by a test);
  - on the page title (`st.title`);
  - on the teacher's "Logos" sidebar option;
  - on the admin's "🤖 Artemis" button.

  The titles and buttons use the `ai_model_suffix` translation key.
  `screen_logos` itself is unchanged, so the full demo and the test site
  are unaffected.
- Tests in `tests/test_translations.py` check that each role guide names
  every screen of its role, and that the tour names real screens and
  buttons. Update the guides when screens change.

### Privacy / consent on the test site (added 2026-11-24, user in Madrid)
The user asked for a consent box and "any other legal things". Real
testers, possibly minors, use the site, so the following was added. None
of it applies to the full demo.
- **No viewable passwords**: `users._encrypted_copy` stores
  `encrypted_password = NULL` in test mode. `get_plaintext_password`
  always returns None there, and `app.py` calls
  `users.forget_all_encrypted_passwords()` on every page load (see
  "Updating a hosted app in place" above for why it's not cached). The admin sees
  `password_hidden_public_test` instead of a password. Login still uses
  the PBKDF2 hash.
- **Signup consent**:
  - There's a privacy-notice expander (`privacy_notice_body`), written to
    cover the GDPR art. 13 points: controller and contact, purpose, data
    collected, recipients (Groq, Streamlit Cloud, Supabase), legal basis
    art. 6.1.a, under-14 rule (LOPDGDD art. 7), retention, rights, and
    the AEPD.
  - Two required checkboxes: research-only data use, and "14+ or
    guardian consent".
  - `users.create_student_with_subjects(..., consent_version=...)` refuses
    to sign up without consent, and stores `users.consent_at` /
    `consent_version` (`config.PRIVACY_NOTICE_VERSION`; bump it when the
    notice text changes).
  - The contact shown comes from the optional `RESEARCH_CONTACT` secret,
    with a fallback pointing to the feedback form. Don't fill it in with
    the user's email yourself; they set it.
- **Withdrawal / erasure**: a "Borrar mi cuenta y mis datos" two-step
  button on the student *Main menu* (test mode) runs `users.delete_user`
  plus `persistence.flush_now()`. `delete_user` now also clears
  `submission_answers`, `notes`, `study_goals`, `bug_reports`,
  `question_bank`, `announcements` and `exercises`, which it used to miss.
  Backup snapshots rotate through 24 hour-of-day slots
  (`snapshots/tutorai-hour-HH.db`), so deleted data leaves every backup
  within 24 h, as the notice promises. One older dated snapshot,
  `snapshots/tutorai-20261124-20.db`, predates the rotation and isn't
  overwritten. The user chose to leave it, since the end-date wipe deletes
  it.
- **AI transparency**: a caption above the chat input ("Estás hablando
  con una inteligencia artificial…"), plus lines in the guide and notice.
- **Usernames**: hints asking for a nickname and a new password.
- **Automatic end date** (`project_end.py`, user's ask: "I feel like I'll
  forget it"). On `config.PROJECT_END_DATE` (default `2027-06-30`, a UTC
  calendar day, quoted in the privacy notice) all test-site data is
  deleted, by two independent paths:
  - The app: at the top of every page load in test mode,
    `project_end.wipe_everything()` runs before anything restores or opens
    the DB. It calls `persistence.disable_permanently()`, deletes the
    local DB, marker, key file, chroma and documents, and deletes every
    Supabase object. It then shows only `translations.PROJECT_CLOSED_MESSAGE`
    (no login at all) and `st.stop()`s. `st.set_page_config` moved to the
    top of `app.py` for this.
  - GitHub Actions: `.github/workflows/delete-test-data.yml` runs daily
    with `python -m tutorai.project_end`. Every run calls
    `touch_supabase()`, which lists the bucket and calls `/rest/v1/`, to
    keep the free project from pausing after 7 inactive days. It deletes
    every bucket object on or after the end date, even if the sleeping
    app is never opened. Before 2026-12-11 the job returned before
    contacting Supabase on non-end dates, which is why the project paused.
    A failed listing turns the run red, and GitHub emails the owner. It needs repo secrets `SUPABASE_URL`,
    `SUPABASE_SERVICE_KEY` and `SUPABASE_BUCKET`, which the user added by
    hand (no `gh` CLI on this Mac). On 2026-12-11 the user confirmed a
    manual dry run went green, so the secrets are in place. Manual "Run workflow" defaults to
    `--dry-run`, which only lists.
  - The repo is private, so GitHub's 60-day auto-disable of scheduled
    workflows (public repos only) doesn't apply. It uses a few free
    Actions minutes a month.
  - The full demo is never affected.
- **Still the user's job** (told to them): check with their school about
  minors; optionally set `RESEARCH_CONTACT`; export anything needed for
  the write-up before 30 June 2027; optionally delete the Supabase
  project and the Cloud app afterwards.

## Testing

- `tests/` mirrors `tutorai/` module-by-module (`tests/test_users.py`
  tests `tutorai/users.py`, etc.), using `pytest`.
- `tests/conftest.py` has an autouse fixture that points `config.DB_PATH`,
  `SECRET_KEY_PATH`, `CHROMA_DIR` and `DOCUMENTS_DIR` at temp paths and
  calls `db.init_db()` before every test, so the test suite never touches
  the real `data/`. The two folder paths were added after a
  `project_end.wipe_everything()` test deleted the real
  `data/chroma_db`/`data/documents` (restored from the
  `~/Desktop/TutorAI-backup-2026-11-24.zip` backup). Any new config path
  that code deletes must be redirected here too.
- `rag.py` isn't unit tested — it needs the real `sentence-transformers`
  embedding model, which isn't worth mocking for this project's size.
  `chat.py` talks to Groq over the network, so its tests mock
  `tutorai.chat._client` (`unittest.mock`) instead of hitting the real
  API; `ask_tutor` (which also hits RAG) is not tested for the same
  reason as `rag.py` itself.
- Run with: `pip install -r requirements-dev.txt && pytest`.
- `app.py` itself has no pytest coverage (it's all Streamlit calls, not
  pure functions) — when restructuring its screens, it was instead
  smoke-tested with `streamlit.testing.v1.AppTest`: log in as each role
  by setting `at.session_state["username"]` directly (clicking through
  the actual login form tripped an AppTest harness quirk unrelated to
  the app itself — a stale-widget-ID `KeyError` after any rerun that
  follows submitting a `type="password"` field), then `nav_radio.set_value(...).run()`
  through every screen option, asserting `at.exception` is empty. Always
  run this against a `/tmp` copy of `data/tutorai.db`, never the real one.

## Setup already done on this machine

- Installed: streamlit, python-dotenv, langchain, langchain-community,
  langchain-text-splitters, langchain-chroma, chromadb, pypdf,
  cryptography, openai, sentence-transformers (see `requirements.txt`).
- A `.env` file at the project root (gitignored) holds `GROQ_API_KEY` —
  get a free key at https://console.groq.com and put it there; `config.py`
  loads it via `python-dotenv` at startup, so no shell exporting needed.
  No local model server (Ollama or otherwise) is required anymore — the
  first PDF upload/search downloads the small (~22 MB) local embedding
  model automatically.
- The local `data/tutorai.db` already has an admin plus the seeded test
  accounts. On a brand-new machine, `python3 -m tutorai.create_admin`
  creates an admin. Alternatively, starting the app on an empty database
  creates `admin_demo` / `1234` automatically via `seed_demo_if_empty`.

## Known gotcha (fixed)

`run.sh` used to call plain `streamlit run app.py`. On a machine that has
never run Streamlit before, Streamlit blocks on an interactive "enter your
email" welcome prompt the first time — invisible/silent when launched from
a script instead of a terminal, looking like the script "does nothing."
Fixed by adding `--server.headless true`, which skips that prompt
entirely. Verified by removing `~/.streamlit/credentials.toml` and
confirming `./run.sh` still starts cleanly.

## Decisions made along the way

- One prompt per subject + a shared grade modifier, not ~70 fully
  separate prompts (user's choice, for maintainability).
- Chat deletion follows the project's existing confirm-then-delete
  pattern (same two-step shape as the admin's delete-user button), and
  the chat-picker radios are now numbered ("1. Matemáticas (3º ESO)").
  Two chats on the same subject used to produce two identical labels, and
  `chat_labels.index(...)` always resolved that to the first one — merely
  confusing while the only action was switching chats, but it would have
  meant deleting the wrong chat.
- Storage moved from a `data/users.json` + per-user chat JSON files to a
  single SQLite database (`data/tutorai.db`), specifically so chats,
  users, and the future tests feature all live in one place (user's
  explicit choice, mid-build — the JSON version was written and tested
  first, then replaced).
- Admin is pre-seeded via `create_admin.py`, not signup — "limited to
  myself" per the user. Teachers self-signup and self-declare which
  grade+subject pairs they teach (no admin approval step). Students link
  to teachers either by searching by username (seeing every matching
  teacher's full subject list) or by join code — both paths were
  explicitly requested, not just one.
- Subject/grade names are kept as official Spanish curriculum terms in
  both language modes (not translated).
- A student's subject links are capped at their own grade or exactly one
  grade below (`users.allowed_link_grades`) — added after the user
  noticed seeded students had subjects spanning very distant grades,
  which didn't reflect a realistic "retaking one subject" scenario.
- Classes were first modeled as one homeroom per grade (a pure grouping,
  unrelated to subjects/teachers). The user then asked to "connect each
  student to various classes" with "teachers teaching 3-5 classes each,"
  which doesn't fit a one-per-grade model — clarified via question, then
  split into two concepts: `classes.py` (teacher+grade+subject, what
  students connect to several of) and `homerooms.py` (the original
  grade-homeroom idea, kept as a *separate* concept per the user's
  follow-up: "there is also one common homeroom per a certain amount of
  students per grade"). The old `classes` table's data wasn't thrown
  away — `db.py`'s migration renames it straight into `homerooms` since
  the shape matched exactly.
- Teachers teach 3-5 classes, students connect to 2-4 (`seed_test_data.py`
  has one-off top-up passes — `top_up_teacher_assignments` /
  `top_up_student_links` — so accounts seeded under the old, lower
  ranges still end up in the new ones after a re-run).
- Ollama errors used to distinguish "not installed" from "installed but
  not running," pointing to https://ollama.com/download only in the
  former case (`chat.is_ollama_installed()` / `tutor.is_ollama_installed()`),
  since a student with no Ollama at all needed different instructions
  than one who just hadn't run `ollama serve` yet. Superseded by the
  Groq migration (see "What this is") — the check is now just
  `chat.is_api_key_configured()` (is `GROQ_API_KEY` set?), since there's
  no local install/server distinction to make with a cloud API.
- Logos (teacher test-drafting chatbot) reuses `chat_storage.py` as-is
  for its conversations -- same `chats`/`chat_messages` tables as
  Socrates, just owned by a teacher's username instead of a student's,
  since the schema never assumed a role. `chat.py`'s model-call plumbing
  was factored into a shared helper (`_call_ollama_chat` at the time,
  renamed `_call_groq_chat` in the later Groq migration) so `ask_assistant`
  doesn't duplicate `ask_tutor`'s request/response handling -- it just
  skips the RAG step entirely, per the earlier explicit instruction not
  to add RAG for teachers/admin yet.
- Artemis was originally just a display name (`config.ASSISTANT_NAMES`)
  with no chat behind it -- the user clarified all three names are
  meant to be actual AI assistants, so Artemis got the same base chat
  architecture as Logos (`chat.ask_assistant`, no RAG), renamed from
  `ask_logos` since the function was already role-agnostic. Unlike
  Socrates/Logos, Artemis isn't tied to a grade+subject (admin manages
  the whole platform, not one class), so it gets exactly one persistent
  chat instead of a switchable list.
- Logos's "analyze student struggles" mode is a second system prompt
  (`build_logos_analysis_prompt`), not a tool-calling agent -- the
  linked students' chat transcripts for that class are gathered once at
  chat-creation time (`build_class_activity_summary` in `app.py`,
  capped at `MAX_ACTIVITY_SUMMARY_LENGTH` chars as a simple context-
  window guard) and baked directly into the system prompt, then Logos
  is immediately asked an auto-sent opening question so the teacher sees
  a result without having to prompt it first.
- Teacher-uploaded exam material is RAG, but deliberately kept in its
  own chromaDB collection rather than the shared student one -- the
  earlier "no RAG for teachers yet" deferral was about not mixing this
  in carelessly, not about avoiding RAG forever.
- `chats.mode` ("draft"/"analyze", NULL for non-Logos chats) was added
  after the user pointed out that "analyze" chats should rely only on
  the baked-in student activity summary, never mix in a teacher's
  exam-material RAG context -- initially both Logos modes shared
  `ask_logos_with_material` for ongoing messages on the assumption that
  an empty/irrelevant retrieval is harmless, but that still meant
  drafting material could surface mid-analysis. Now ongoing messages
  check `chat["mode"]` and only "draft" (or legacy chats predating this
  column) get the RAG-enabled path.
- Moved all modules from flat root-level files into a `tutorai/` package
  plus a `tests/` directory with `pytest` coverage (user's explicit
  choice, 2026-06-20, overriding `AGENTS.md`'s earlier "keep it flat, no
  package structure" guidance — `AGENTS.md` has been updated to match).
  Entry-point scripts are now run as `python3 -m tutorai.<name>`, and the
  Streamlit app as `python -m streamlit run tutorai/app.py`, instead of
  as bare scripts, so the package's absolute imports resolve.
- `chat.generate_structured_test` sends its prompt as a `role: "user"`
  message, not `role: "system"` with no user turn at all -- discovered
  by manual testing that Mistral via Ollama completely ignores format
  instructions in a system-only conversation and emits unrelated
  training-data-like snippets instead (e.g. random algebra word
  problems), even though the *exact same text* sent as a user message
  reliably produces well-formatted output. `ask_assistant` and
  `ask_logos_with_material` were unaffected since they always have at
  least one prior user turn in the conversation by the time they're
  called.
- Structured tests are multiple-choice only and one-shot generated (not
  part of the open-ended Logos chat above), per the user's choice, since
  a strict parseable format is much more reliable to get from a small
  local model as a single dedicated call than as part of free-flowing
  conversation. `exams.parse_structured_test` is deliberately tolerant
  (returns whatever it can parse rather than raising) since the model
  still occasionally undershoots the requested question count.
- Flashcards are generated deterministically (question text + the
  correct option's text), not via another LLM call -- per the user's
  ask, and also because the machine running this (8GB RAM, no dedicated
  GPU) is already tight on resources for one local model at a time; see
  the performance note below.
- Persistent logins use a token in the URL (`st.query_params`) backed by
  a `sessions` table, not Streamlit's `st.session_state` alone --
  `session_state` lives only in server memory and is wiped on every
  restart, which is exactly the problem the user asked to fix. No
  expiry is implemented yet (a token works forever until logout);
  that's a known gap, not an oversight, given the project's size.
- Admin can now both add a teaching assignment to any teacher (mirrors
  the teacher's own self-service "My classes" form) and move a student
  from one class to another (`users.move_student_link`: links the new
  class first, raising if invalid, before unlinking the old one, so a
  bad move never leaves the student with neither).
- Artemis moved out of the admin management radio into its own sidebar
  button below a divider (user's explicit ask: keep it "separate to
  other features in the admin UI"), and got the ability to actually
  perform admin actions, not just talk about them (user's explicit ask).
  Considered Ollama's native tool-calling for this, but rejected it: the
  project already hit one case of a small local model (Mistral via
  Ollama) ignoring format instructions when there's no user turn to
  anchor them (see the structured-test decision below), so a hand-rolled
  strict text format parsed with the same regex approach as
  `exams.parse_structured_test` was judged more reliable on this
  hardware than depending on a model-specific tool-calling feature.
  First built with a confirm/cancel button before any action ran (mirroring
  the project's existing confirm-before-delete pattern), but the user
  explicitly rejected that: "it needs to be so I can ask the AI to do it
  and it can do it, not just that it tells me how to do it." So
  `app.py`'s `run_proposed_artemis_action` now calls
  `artemis_actions.execute_action` immediately once Artemis's reply
  contains a parseable `ACTION: .../END_ACTION` block, with the result
  (success or failure) appended as Artemis's own follow-up chat message
  -- no human approval step. The remaining safeguard is structural, not
  a confirmation step: the ability list itself is a strict subset of
  what the admin dashboard can already do (no admin-account creation),
  and `execute_action` separately refuses to delete the
  currently-logged-in admin's own account, so Artemis still can't do
  anything a human admin couldn't already do through the UI -- it just
  no longer needs a click to do it.
- `artemis_actions.parse_proposed_action`'s regex was initially strict
  (required a literal `ACTION:` prefix and `END_ACTION` terminator,
  exact-case `PARAM_` keys), and silently failed on real Mistral output
  -- tested live against a running Ollama instance (not just mocked),
  Mistral wrote the bare ability name with no `ACTION:` prefix and no
  `END_ACTION` line at all, so the original regex never matched and
  "do it for me" requests did nothing with no visible error. Rewritten
  to only require the ability name to start a line (after an optional
  `ACTION:` prefix), case-insensitively, and to collect `PARAM_` lines
  immediately after it until a blank line, an unrelated line, or
  `END_ACTION` -- the same "tolerate a small local model not complying
  perfectly" philosophy as `exams.parse_structured_test`. That same live
  test also surfaced a second, more serious gap: Mistral wrote the grade
  as "1er ESO" instead of the official "1º ESO", and nothing validated
  it -- `users.create_student`/`homerooms.assign_homeroom` happily store
  whatever grade string they're given, which would have crashed
  `users.allowed_link_grades` (it indexes into `subjects.GRADES`) the
  first time anyone tried to link that student to a teacher. Fixed with
  `artemis_actions._validate_grade`/`_validate_subject`, called before
  `create_student`, `add_teaching_assignment`, and
  `link_student_to_teacher` -- an invalid grade or subject now fails
  with a clear message instead of corrupting a user record.
- The Socratic tutor now gives real content, not only questions, once a
  student is stuck (user's ask: "it can actually give a bit of data to
  help the user if they are stuck"). Done entirely in
  `prompts.COMMON_RULES` as a three-rung ladder -- simpler question
  first, then the one missing fact/formula/definition/rule (plus a
  worked example that must use DIFFERENT numbers than the student's own
  exercise), then one concrete step -- with "never state the final
  answer" left intact, so the student still finishes the exercise
  themselves. Two things had to be added after live testing against
  Groq:
  - A precedence line at the top of `COMMON_RULES` saying the subject
    focus is only the *default* stance. Several `SUBJECT_FOCUS` entries
    say things like "rather than reciting facts for them" or "rather
    than summarizing the philosophers' positions," which actively fought
    the new hint rules -- humanities chats kept answering "no tengo ni
    idea" with yet another broad question while maths/physics chats
    hinted correctly straight away.
  - An explicit rule for open questions (explain the causes of X,
    analyse a poem): there the student's own developed reasoning *is*
    the answer, so the model was treating every relevant fact as
    forbidden. It's now told to name ONE element (one cause and its
    date, one device the text uses) and have the student develop it,
    never the full list.
  Prompt wording alone turned out not to be enough: measured live
  against Groq over 8 humanities conversations, only 4/8 stuck-student
  replies actually contained content (maths and physics were reliable
  from the start; Historia/Filosofía/Biología kept answering "no tengo
  ni idea" with one more broad question). So the *Chat* screen also got
  a "💡 Estoy atascado, dame una pista" button, shown once a chat has
  at least one student message. It sends the fixed
  `hint_request_message` string as a normal student turn, reusing the
  `prefill_exercise_text` session-state path the Exercises screen
  already used, so there is no second send path to keep in sync. Asking
  explicitly is what makes it deterministic -- 5/5 on the same subjects
  that failed before.
- The hint button calls `chat.ask_tutor(..., use_rag=False)`, and that
  flag exists because of a bug the button exposed: the hint message is
  the same topic-free sentence every time, and
  `rag.retrieve_relevant_chunks` has no relevance threshold -- Chroma's
  `similarity_search` always returns its top `NUM_CHUNKS_TO_RETRIEVE`
  chunks no matter how badly they match. With only a maths PDF uploaded,
  clicking "dame una pista" in a philosophy chat came back explaining
  rational numbers, and in a history chat explaining complex-number
  modulus. Skipping retrieval for that one message fixes it and loses
  nothing, since the conversation history already says what the student
  is working on. NOTE: the same missing threshold still affects ordinary
  chat messages -- there it is mostly harmless, because a message that
  names its own topic keeps the model anchored even with irrelevant
  chunks attached, but a relevance cutoff in `rag.py` would be the real
  fix (see "Not yet built").
- Per-question test review for teachers was added as a new
  `submission_answers` table (one row per question per submission)
  rather than reconstructing it after the fact, since `test_submissions`
  only ever stored the total score -- there was no way to recover which
  option a student picked for a specific question once submitted.
  `submit_test` now writes a `submission_answers` row for every
  question, not just the wrong ones (`flashcards` already covered wrong
  answers specifically; this table needed the full picture, right
  answers included, so review shows ✅ questions too). Submissions made
  before this feature existed have no rows here --
  `get_submission_review` returns `[]` for those, and the UI shows a
  "no detailed answers were saved" caption instead of an empty-looking
  blank.

## Known gotcha: hardware constraints on local generation (historical, Ollama era)

This section describes the original local-Ollama era and no longer
applies to chat generation, which now runs on Groq's cloud hardware (see
"What this is") -- `generate_structured_test` and every other chat call
are no longer bounded by this machine's RAM, and `ollama ps` no longer
applies to anything.

This machine has 8GB RAM and no dedicated GPU (Apple M2, unified
memory). Running Mistral (~5.3GB loaded) was already a significant
fraction of that, so layering on a second model concurrently was
expensive. That constraint is *why* `rag.py`'s embedding step still
skips loading the embedding model when a collection is empty
(`_collection_has_documents` checks the chromaDB collection's document
count first, via a plain `chromadb.PersistentClient`, before
`get_vector_store` ever constructs the `HuggingFaceEmbeddings` object) --
that optimization survived the Groq migration since embeddings still run
locally, even though the original 30-60+ second generation times it was
written alongside (inherent to a 7B model on this hardware) no longer
happen for chat.

## Known gotcha (db.py / users.py / chat_storage.py)

`data/tutorai.db` is gitignored since it contains password hashes,
encrypted passwords, and private chat content — don't remove it from
`.gitignore`. There is no migration script from the old JSON format; the
JSON files were deleted during the SQLite migration since no real user
data existed yet.

## Security note: admin can view passwords (deliberate tradeoff)

`crypto.py` encrypts every password with `cryptography`'s Fernet
(symmetric, authenticated encryption) using a key stored at
`data/secret.key` (gitignored, generated on first use). `users.get_plaintext_password`
decrypts it for the admin dashboard's "view password" field.

This was the user's explicit choice after being warned: I first
recommended keeping passwords hash-only and using the existing
password-reset button instead, since reversible encryption means
anyone who gets `data/secret.key` *and* the database can recover every
real student's and teacher's actual password — not just test accounts.
The user chose "store passwords reversibly for everyone" anyway. Login
verification itself still uses the one-way PBKDF2 hash and is
unaffected; only the new admin-facing feature carries this risk.

Practical implications to keep in mind:
- `data/secret.key` must never be committed or shared — treat it like a
  master password.
- Accounts created before this feature existed (or whose password was
  never reset since) have `encrypted_password = NULL` and show "not
  available" in the admin view until their password is reset.
- Test accounts (`seed_test_data.py`) intentionally use a simple shared
  password (`"1234"`, in `PASSWORD`) since they're "just to test out"
  per the user — every run resets all test accounts back to it via
  `reset_test_passwords`, even ones seeded under an older, more complex
  test password.

## Not yet built

- Per-chat model selection (currently one global model for all chats).
- No relevance threshold on RAG retrieval — `rag.retrieve_relevant_chunks`
  returns Chroma's top `config.NUM_CHUNKS_TO_RETRIEVE` chunks even when
  every one of them is about a different subject, so a student with one
  maths PDF uploaded gets maths chunks attached to their history chat.
  Worked around for the hint button (`ask_tutor(use_rag=False)`, see the
  decision note above) but not fixed properly: that would mean using
  `similarity_search_with_relevance_scores` and dropping chunks below a
  tuned cutoff.
- Renaming chats. (Deleting a chat is now built — see
  `chat_storage.delete_chat` and the "Eliminar chat" button on the
  student's *Chat* screen, the teacher's *Logos* screen, and the admin's
  *Artemis* screen. Unlinking a student from a teacher is built too —
  admin's Students menu has a remove button per link.)
- RAG for Artemis (admin) — explicitly deferred by the user; Logos
  (teacher) got it once the user asked for exam-material upload, but
  Artemis still has none.
- Multiple-choice only for published/auto-graded tests (per the user's
  choice) — Logos's freeform "Draft a test" mode can still produce mixed
  question types (short answer, open-ended), but those stay
  print-only via `exams.save_test`, not completable in the app.
- No way to un-publish a test or let a student retake one — one
  attempt per student per test, enforced at the DB level
  (`test_submissions` UNIQUE constraint), with no override path yet.
- Self-service password reset still doesn't exist, but admin can now
  reset any user's password from the dashboard as a workaround.
- No session expiry — a persistent login token (`sessions.py`) is valid
  forever until the user explicitly logs out.
- Admin can't change a user's role (e.g. promote student to teacher) or
  create another admin from the UI — delete+recreate is the only path,
  and admin creation stays exclusively in `create_admin.py`.
- `tutor.py` (CLI) has no path for a teacher to add teaching assignments,
  browse-search for students, or any of the new admin actions (add/
  delete user, change password, regenerate join code) — only student
  login + join-code linking works there. Use the web app for everything
  else.
