✅ TODO – Update Mobile App to Use Mobile API 

This file is a strict, step‑by‑step implementation guide to migrate the KivyMD mobile app to consume the new Flask Mobile API (/api/mobile/*). 

⚠️ This is intentionally procedural. Follow steps in order. Do not skip. 

 

Phase 0 – Preconditions (Verify First) 

✅ Mobile API endpoints exist under /api/mobile/* 

✅ Backend mobile API tests are passing 

✅ Mobile app test suite is runnable (pytest works) 

 

Phase 1 – Configure Mobile API Base URL 

Open mobile .env 

Set API base URL: 

1     API_BASE_URL=http://127.0.0.1:5000/api/mobile 

2      

Confirm settings.API_BASE_URL is used everywhere (no hardcoded URLs) 

 

Phase 2 – Update ApiClient (Core Migration) 

Open app/services/api_client.py 

Ensure self.base_url = settings.API_BASE_URL 

Add a private GET helper that: 

Handles timeouts 

Returns None on 404 

Catches JSON decode errors 

Implement mobile‑API methods (paths must be relative): 

fetch_courses() → GET /courses 

fetch_modules(course_id) → GET /courses/<id>/modules 

fetch_steps(module_id) → GET /modules/<id>/steps 

fetch_module_progress(module_id) → GET /modules/<id>/progress 

submit_step(step_id, answer) → POST /steps/<id>/submit 

Remove or stop using any legacy /api/* or /modules/* paths 

 

Phase 3 – Update Authentication Flow 

Open app/services/auth_service.py 

Ensure login uses the mobile API session (cookies allowed) 

Do NOT introduce JWT yet (session auth is acceptable for now) 

Confirm requests.Session() is reused across requests 

 

Phase 4 – Update DashboardViewModel 

Open app/viewmodels/dashboard_vm.py 

Replace module loading logic: 

Old: load modules directly 

New: load courses first 

Update load_modules() to: 

Call api_client.fetch_courses() 

Populate self.modules from course list 

Handle None as network failure 

Ensure loading / retry flags update correctly 

 

Phase 5 – Update Lesson Loading Flow 

Open LessonRunnerViewModel 

Remove any assumption that steps are embedded in modules 

Load steps explicitly using: 

api_client.fetch_steps(module_id) 

Convert step JSON → Step.from_json() 

Initialize lesson state only after steps load successfully 

 

Phase 6 – Progress & Resume Integration 

Update lesson start to fetch progress: 

GET /modules/<id>/progress 

Map completed_step_ids to local index 

Set initial step index correctly 

On step completion: 

Call submit_step(step_id, answer) 

Update local progress only on success 

Persist last viewed step using existing PersistenceService 

 

Phase 7 – Update Tests (Required) 

Open mobile test mocks 

Replace all mocked URLs: 

/api/* → /api/mobile/* 

Update dashboard tests: 

Mock GET /api/mobile/courses 

Update lesson tests: 

Mock GET /api/mobile/modules/<id>/steps 

Update submission tests: 

Mock POST /api/mobile/steps/<id>/submit 

Ensure no test references legacy endpoints 

 

Phase 8 – Validation Run 

Run pytest 

Fix failures only in this order: 

ApiClient tests 

DashboardViewModel tests 

LessonRunner tests 

UI‑level tests 

Run mobile app manually 

Verify: 

Dashboard loads data 

Lessons load steps 

Progress updates correctly 

App resumes after restart 

 

Phase 9 – Cleanup 

Remove unused legacy API methods 

Remove commented‑out old endpoints 

Confirm mobile app depends only on /api/mobile/* 

 

✅ Completion Criteria 

Mobile app uses only /api/mobile/* 

No hardcoded URLs exist 

All tests pass 

Offline + retry behavior still works 

 

Rule: The mobile app must never depend on web or admin routes. This TODO defines a clean, final migration path. 