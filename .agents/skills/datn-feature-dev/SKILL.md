---
name: datn-feature-dev
description: >-
  End-to-end feature development workflow for the Personal Finance App (DATN)
  covering MySQL schema, Spring Boot 3.2.5 backend (Java 21), JUnit 5/Mockito
  tests, Android Kotlin MVVM frontend (com.example.personalfinance), and mds/
  documentation updates. Use whenever adding, modifying, or completing a
  feature, REST API endpoint, database field, or Android screen in this project.
---

# DATN Feature Development Workflow

Follow this 5-step workflow whenever implementing or modifying a feature in the
Personal Finance App (`D:\Project\DATN`).

## Project Conventions (Always Respect)

- **Backend**: Spring Boot 3.2.5, Java 21, MySQL 8.0 (`personal_finance_app`, `utf8mb4_unicode_ci`), Spring Data JPA / Hibernate, Firebase Admin SDK, ONNX Runtime Java.
- **Backend package**: `com.example.financebackend`
- **Android**: Kotlin Native, MVVM, ViewBinding, Retrofit2, Firebase Auth, Google ML Kit OCR, YOLOv8 TFLite.
- **Android package**: `com.example.personalfinance`
- **Docker Compose**: `docker-compose.yml` (`name: personal-finance-app`, relative paths `./database`, `./backend/uploads`, `./backend/logs`). Never add `-v` to `docker compose down` unless the user explicitly asks to wipe DB data.
- **AI OCR model**: `gemini-3.5-flash-lite` via `GEMINI_API_KEY` env var or local `ai-settings.properties`, with automatic fallback to `ReceiptParser`.
- **Secrets safety**: NEVER commit, echo, hardcode, or copy keys/contents from:
  - `android-app/app/google-services.json`
  - `backend/src/main/resources/firebase-service-account.json`
  - `backend/src/main/resources/ai-settings.properties`
  - `.env`, `*.keystore`, `*.jks`

---

## Step 1: Database (`database/`)

Skip if no table or column change is required.

1. Update `database/schema.sql` using `utf8mb4_unicode_ci` and proper PK/FK/indexes.
2. Add default seed rows to `database/seed_data.sql` only when introducing shared defaults.
3. Ensure `spring.jpa.hibernate.ddl-auto=validate` stays satisfied: entity column names, types, nullability, and lengths must match `schema.sql` exactly.

---

## Step 2: Backend (`backend/`)

Follow the 5-layer architecture strictly:

1. **Model (`model/`)**: JPA `@Entity` + Lombok matching the MySQL table.
2. **DTO (`dto/`)**: Request/Response DTOs — never expose JPA entities directly in controllers.
3. **Repository (`repository/`)**: Extend `JpaRepository`, add scoped query methods (typically filtered by `userId`).
4. **Service (`service/`)**:
   - Put business logic in the service layer, not controllers.
   - Annotate write operations with `@Transactional`.
   - Validate domain rules and throw `BadRequestException` (400) or `ResourceNotFoundException` (404) with clear **Vietnamese** messages (handled centrally by `GlobalExceptionHandler`).
   - When modifying/deleting transactions, reverse old account balances before applying new ones and clean up physical files under `uploads/` when deleting images.
   - When creating/updating categories, reject case-insensitive trimmed duplicates.
5. **Controller (`controller/`)**:
   - Use `@Valid` on request bodies.
   - Wrap responses in `ApiResponse.success(message, data)`.
   - Keep REST paths consistent under `/api/<resource>`.

---

## Step 3: Backend Unit Tests

1. Add or update JUnit 5 + Mockito tests under `backend/src/test/java/com/example/financebackend/` covering the happy path and validation/edge cases.
2. Run the test suite using **JDK 21** (`JAVA_HOME=C:\Program Files\Java\jdk-21`).
   - If Surefire hangs with a ByteBuddy pipe error on Windows, pass `-javaagent` pointing to `byte-buddy-agent-1.14.13.jar` in `argLine`.
3. Confirm existing tests still pass alongside the new ones (do not ignore failures).

---

## Step 4: Android Frontend (`android-app/`)

Follow MVVM + ViewBinding under `com.example.personalfinance`:

1. **API (`api/ApiService.kt`)**: Declare Retrofit endpoint(s) matching the backend route, HTTP method, query/path params, and `ApiResponse<T>` wrapper.
2. **Models (`models/domain/`, `models/dto/`)**: Add/update Kotlin data classes matching backend JSON fields.
3. **Repository (`repositories/`)**: Add call wrapper using `ApiClient.getApiService()` and `ApiCallback<T>`.
4. **ViewModel (`viewmodels/`)**: Expose `LiveData` state and delegate network calls to the Repository.
5. **UI (`activities/`, `fragments/`, `adapters/`, `res/layout/`)**:
   - Use ViewBinding (avoid deprecated synthetic imports).
   - Keep user-facing text in Vietnamese (prefer `res/values/strings.xml`).
   - Handle loading, empty, success, and error states cleanly.
   - Remember: on Emulator the backend URL is `http://10.0.2.2:8080/`; on a real phone users can long-press the logo on `LoginActivity` to set the LAN IPv4 address.

---

## Step 5: Sync Documentation (`mds/`)

1. Update the relevant specification file(s) in `mds/02-features/` (and `mds/01-database/` if schema changed).
2. Update `mds/traceability-matrix.md` and `mds/_progress.md` if new endpoints, tables, or features were added.
3. Keep note of any changes that should later be reflected in the thesis Word report (test counts, API counts, table counts, AI model names).
4. Before finishing, summarize:
   - Files created/modified
   - Verification run (tests executed and pass/fail count)
   - Any manual step the user must perform (e.g., DB migration, Gradle Sync, backend restart)
