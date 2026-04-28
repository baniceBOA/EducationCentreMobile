# Mobile API Migration TODO

## Phase 1 – Configuration
- [ ] Update `.env` with `API_BASE_URL=http://127.0.0.1:5000/api/mobile`
- [ ] Update `app/config.py` default to use mobile API base URL

## Phase 2 – ApiClient Core Migration
- [ ] Rewrite `app/services/api_client.py`
  - Add `_get` helper (timeout, 404 → None, JSON decode error handling)
  - Add `fetch_courses()` → GET `/courses`
  - Add `fetch_modules(course_id)` → GET `/courses/<id>/modules`
  - Add `fetch_steps(module_id)` → GET `/modules/<id>/steps`
  - Add `fetch_module_progress(module_id)` → GET `/modules/<id>/progress`
  - Add `submit_step(step_id, answer)` → POST `/steps/<id>/submit`
  - Remove legacy `get_module()` and `get_all_modules()`

## Phase 3 – Authentication Flow
- [ ] Rewrite `app/services/auth_service.py`
  - Switch to `requests.Session()` with cookie-based session auth
  - Remove JWT/Bearer token logic
  - Update login/signup to use session

## Phase 4 – DashboardViewModel
- [ ] Update `app/viewmodels/dashboard_vm.py`
  - Call `fetch_courses()` instead of `get_all_modules()`
  - Handle `None` as network failure
  - Import `Module` model

## Phase 5 – LessonRunnerViewModel
- [ ] Update `app/viewmodels/lesson_runner_vm.py`
  - Load steps via `fetch_steps(module_id)`
  - Fetch progress on start
  - Call `submit_step()` on completion

## Phase 6 – Models Cleanup
- [ ] Fix `app/models/module.py` duplicate `__init__`

## Phase 7 – Tests Update
- [ ] Update `tests/conftest.py` mock URLs to `/api/mobile/*`
- [ ] Update `tests/unit/test_api_client.py`
- [ ] Update `tests/unit/test_dashboard_vm.py`
- [ ] Update `tests/unit/test_auth_service.py`
- [ ] Update `tests/unit/test_lesson_runner.py`

## Phase 8 – Validation
- [ ] Run `pytest` and fix failures

## Phase 9 – Cleanup
- [ ] Remove unused legacy methods
- [ ] Remove commented-out code
- [ ] Confirm no hardcoded URLs remain

