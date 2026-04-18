This roadmap is designed for a strict **TDD (Test-Driven Development)** workflow, treating the mobile application as a lightweight UI layer and data processor for your existing Flask backend.

---

## 🛠 Phase 1: Foundation & TDD Environment
* [ ] Initialize virtual environment and install KivyMD 2.0.0, Kivy 2.3.0, and `pytest`.
* [ ] Configure `pytest.ini` for module discovery.
* [ ] Set up `conftest.py` with mock API responses (using `requests-mock` or `unittest.mock`).
* [ ] Create a `.env` loader for switching between `localhost:5000` (Dev) and production API URLs.

## 📡 Phase 2: Data Processor & Service Layer (TDD)
* [ ] **Service: Authentication**
    * [ ] Write test for login success/failure using `/api/login` and `/api/signup`.
    * [ ] Implement `AuthService` to handle JWT token storage and retrieval.
* [ ] **Service: Content Fetcher**
    * [ ] Write test for parsing Module/Step JSON data.
    * [ ] Implement `ApiClient` with error handling for 404s or malformed JSON.
* [ ] **Logic: Grading Engine**
    * [ ] Port Python grading logic (Quizzes/Sliders) from the web tests.
    * [ ] Write unit tests ensuring local validation matches backend expectations.

## 🎨 Phase 3: Material 3 UI Core (KivyMD 2.0)
* [ ] **Theming**: Define `theme_cls` in `main.py` using M3 Dynamic Color palettes.
* [ ] **Navigation**: Implement `MDNavigationLayout` with a `MDNavigationDrawer`.
* [ ] **Screen Manager**: Set up transitions between Login, Dashboard, and Lesson screens.
* [ ] **Base Screen Component**: Create a reusable template for lesson steps (Text, Quiz, Media).

## 🚀 Phase 4: Feature Implementation
* [ ] **Dashboard**: Fetch and display a list of available modules in an `MDList`.
* [ ] **Lesson Runner**: 
    * [ ] Implement dynamic loading of steps (Markdown content, interactive sliders).
    * [ ] Add a progress bar that updates as the "Data Processor" validates steps.
* [ ] **State Persistence**: Ensure the app remembers the current step if closed and reopened.

## 🛡 Phase 5: Edge Cases & Production Hardening
* [ ] **Network Resilience**: 
    * [ ] Implement a "Retry" UI for failed API calls.
    * [ ] Add an offline mode indicator (read-only cached data).
* [ ] **Security**: 
    * [ ] Implement secure token storage (using `SharedPreference` on Android via `jnius`).
    * [ ] Ensure `HTTPS` is enforced for production builds.
* [ ] **Hardware Handling**:
    * [ ] Handle Android "Back" button behavior (prevent accidental app exit).
    * [ ] Add "Safe Area" padding for notches and punch-hole cameras.
    * [ ] Test orientation changes (Locked Portrait vs. Auto-Rotate).

## 📦 Phase 6: Build & Deployment
* [ ] **Buildozer Config**:
    * [ ] Update `android.api` to 34+ (Targeting Android 15 compatibility).
    * [ ] Set permissions: `INTERNET`, `WRITE_EXTERNAL_STORAGE`.
* [ ] **CI/CD**: Configure GitHub Actions to run the `pytest` suite before triggering a Buildozer APK build.
* [ ] **Profiling**: Check memory usage on low-end devices using `Kivy` logs.

---

### 💡 TDD Rule of Thumb for KivyMD 2.0:
Whenever you add a new API route or a new interactive "Step" type:
1.  **Test**: Add a sample JSON response to your `tests/unit/test_api_client.py`.
2.  **Model**: Update the corresponding file in `app/models/` to parse that new data.
3.  **UI**: Finally, update the `MDDistribution` or `MDScreen` to display it.