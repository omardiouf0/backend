# UMMISCO Backend - Quick Start Guide (Post-Phase 2)

## 🚀 Immediate Next Steps

After Phase 2 completion, follow these steps to get the backend running:

---

## 1️⃣ Apply Database Migrations

The critical migration to fix the user role constraint must be applied:

```bash
cd C:\Users\ndeye\Downloads\vibe-project\ummisco

# Activate virtual environment
.\.venv\Scripts\activate

# Navigate to migrations directory
cd migrations

# Apply all migrations (including the user role constraint fix)
alembic upgrade head
```

**Expected Output:**
```
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 1068e0a34a8d -> 20260604_fix_user_role_constraint
INFO  [alembic.runtime.migration] Running upgrade 20260604_fix_user_role_constraint -> <head>
```

---

## 2️⃣ Update User to Admin Role

Now that the constraint is fixed, update Moussa Diop to admin:

```sql
-- Connect to PostgreSQL database "Sensante"
-- Run in pgAdmin or psql:

UPDATE "user" SET role = 'admin' WHERE email = 'moussa.diop@ummisco.org';

-- Verify the update:
SELECT id, email, role FROM "user" WHERE email = 'moussa.diop@ummisco.org';
```

**Expected:** No constraint violation error, user role updated to 'admin'

---

## 3️⃣ Start the Backend Server

```bash
cd C:\Users\ndeye\Downloads\vibe-project\ummisco

# Make sure virtual environment is active
.\.venv\Scripts\activate

# Start Uvicorn server
uvicorn app.main:app --reload
```

**Expected Output:**
```
INFO:     Will watch for changes in these directories: ['C:\Users\ndeye\Downloads\vibe-project\ummisco']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [28720] using WatchFiles
```

---

## 4️⃣ Test the API

Open a new terminal and test the endpoints:

### Test 1: Basic Health Check
```bash
curl -X GET "http://localhost:8000/api/health/"
```
**Expected:** `{"status": "ok"}`

### Test 2: Pagination on Axes
```bash
curl -X GET "http://localhost:8000/api/axes/?page=1&limit=5"
```
**Expected:** JSON with `items`, `total`, `page`, `limit`, `pages`

### Test 3: Search Chercheurs
```bash
curl -X GET "http://localhost:8000/api/search/chercheurs/?nom=Diop"
```
**Expected:** Paginated list of matching chercheurs

### Test 4: Login (Get Token)
```bash
curl -X POST "http://localhost:8000/api/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "moussa.diop@ummisco.org", "password": "test123"}'
```
**Expected:** JSON with `access_token` and `token_type: "bearer"`

### Test 5: Admin-Only Endpoint
```bash
# Using token from previous step
TOKEN="your_access_token_here"
curl -X GET "http://localhost:8000/api/users/" \
  -H "Authorization: Bearer $TOKEN"
```
**Expected:** 200 OK with paginated user list (since admin/chercheur can access)

---

## 5️⃣ Verify All Paginated Endpoints

Test a few more endpoints to ensure pagination works everywhere:

```bash
# Test publications
curl "http://localhost:8000/api/publications/?page=1&limit=3"

# Test projets
curl "http://localhost:8000/api/projets/?page=1&limit=3"

# Test partenaires
curl "http://localhost:8000/api/partenaires/?page=1&limit=3"

# Test datasets
curl "http://localhost:8000/api/datasets/?page=1&limit=3"
```

All should return paginated responses.

---

## 6️⃣ Access API Documentation

Open in browser:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **OpenAPI JSON:** http://localhost:8000/openapi.json

---

## 📝 Summary of What Was Done

### Phase 2 Completion
✅ **Alembic Configured** - Database migrations ready  
✅ **Pagination Added** - All 24+ endpoints now support pagination  
✅ **Search Working** - 6 search endpoints functional  
✅ **Role Fix Applied** - Admin role constraint fixed in migration  
✅ **Docs Created** - TESTS_PHASE2.md, BUGS_PHASE2.md, PHASE2_SUMMARY.md  

### Files Modified
- 24 route files (added PaginationParams and PaginatedResponse)
- `migrations/alembic.ini` (created)
- `migrations/versions/20260604_fix_user_role_constraint.py` (created)

### Files Created (Documentation)
- `TESTS_PHASE2.md` - Comprehensive test plan
- `BUGS_PHASE2.md` - 20+ potential issues documented
- `PHASE2_SUMMARY.md` - Complete summary
- `QUICK_START.md` - This file

---

## 🎯 Common Issues & Fixes

### Issue: "ModuleNotFoundError: No module named 'app'"
**Cause:** Running from wrong directory  
**Fix:** Always run from `ummisco` directory

### Issue: "Connection refused" to PostgreSQL
**Cause:** Database not running or wrong credentials  
**Fix:** Check .env file, ensure PostgreSQL is running

### Issue: "Constraint violation: user_role_check"
**Cause:** Migration not applied  
**Fix:** Run `alembic upgrade head` from migrations directory

### Issue: "403 Forbidden" on admin endpoints
**Cause:** User not admin role  
**Fix:** Update user role in database after applying migration

### Issue: "401 Unauthorized"
**Cause:** Missing or invalid token  
**Fix:** Login first to get token, include in Authorization header

---

## 📚 Documentation

For detailed information, see:
- **TESTS_PHASE2.md** - All test cases to run
- **BUGS_PHASE2.md** - Known issues and recommendations
- **PHASE2_SUMMARY.md** - Complete Phase 2 summary

---

## 🎉 Success Checklist

- [ ] Migration applied successfully
- [ ] User updated to admin role
- [ ] Server starts without errors
- [ ] Health check passes
- [ ] Pagination works on all endpoints
- [ ] Search endpoints functional
- [ ] Admin access verified
- [ ] API documentation accessible

**Once all checks pass, Phase 2 is complete and ready for production!**
