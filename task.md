

Here is a structured `todo.md` that breaks down the remaining technical requirements into actionable sprints.

---

## 📝 Project: EducationCentre Mobile (KivyMD 2.0)

### 🟢 Phase 1: Authentication & Security
- [ ] **Implement `AuthService.login()`**: Replace the mock with an actual `POST` request to `/api/login`.
- [ ] **JWT Interceptor**: Update `ApiClient` to automatically attach the `Authorization: Bearer <token>` header to all requests if a token exists in `StorageService`.
- [ ] **Android Secure Storage**: Finalize the `jnius` implementation for `SharedPreferences` to ensure tokens aren't stored in plain text.
- [ ] **Login UI Form**: Add "Show/Hide Password" toggle and email validation regex to the `LoginScreen`.

### 🔵 Phase 2: Core Data Processor (Lesson Runner)
- [ ] **Markdown Parser**: Create a utility to convert standard Markdown (from Flask) into Kivy's `[b]`, `[i]`, and `[size]` markup tags.
- [ ] **Dynamic Component Factory**:
    - [ ] `StepQuizContent`: Implement real-time validation feedback (Green/Red outlines on `MDTextField`).
    - [ ] `StepSliderContent`: Map `MDSlider` values to the `GradingService` threshold logic.
    - [ ] `StepMediaContent`: Implement `FitImage` with a loading spinner for lesson images.
- [ ] **Progress Persistence**: Ensure `PersistenceService` triggers every time `next_step()` is called.

### 🟡 Phase 3: Dashboard & UX
- [ ] **Module List Fetching**: Implement the `on_enter` logic in `DashboardScreen` to refresh modules from the API.
- [ ] **Offline Indicator**: Refine the top-bar warning when `is_offline` is toggled.
- [ ] **Navigation Drawer**: Populate the drawer with "Profile," "My Courses," and "Logout" (which clears `StorageService`).
- [ ] **Theming**: Audit all components to ensure they use M3 roles (e.g., `surface-variant` for card backgrounds).

### 🔴 Phase 4: Network & Error Handling
- [ ] **Global Error Modal**: Create a reusable `MDDialog` for critical "Server Down" errors.
- [ ] **Retry Logic**: Ensure the "Retry" button on the Dashboard properly re-initializes the `ApiClient`.
- [ ] **Connection Listener**: Use Kivy's `Clock` to poll connectivity status and toggle the "Offline" state automatically.

### 🚀 Phase 5: Android 15 Packaging
- [ ] **Buildozer Config**:
    - [ ] Set `android.api = 34` (Targeting Android 15).
    - [ ] Add `INTERNET` and `ACCESS_NETWORK_STATE` permissions.
    - [ ] Include `pyjnius` and `requests` in requirements.
- [ ] **GitHub Actions**: Create `.github/workflows/android.yml` to build the APK/AAB on every push to `main`.
- [ ] **App Icon & Splash**: Add the `EducationCentre` branding assets to the `assets/` directory.

---

### 🛠 Technical Debt / Fixes
- [ ] **Transitions**: Refactor all `MDFadeTransition` references to use the core `FadeTransition` or `SlideTransition` as discussed.
- [ ] **Soft Input**: Verify `Window.softinput_mode = "below_target"` in `main.py` to prevent the keyboard from covering text fields.

---

