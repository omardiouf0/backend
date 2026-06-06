# UMMISCO Backend - Phase 2 Test Plan

## Overview
This document outlines the comprehensive test plan for Phase 2 of the UMMISCO backend, which includes:
1. Alembic database migration configuration
2. Pagination implementation across all endpoints
3. Search functionality

## Prerequisites
- PostgreSQL database `Sensante` is running and accessible
- `.env` file is properly configured with valid JWT_SECRET_KEY
- All dependencies installed in virtual environment

---

## 1. Setup & Configuration Tests

### 1.1 Environment Configuration
**Test:** Verify environment variables are correctly loaded
```bash
cd ummisco
.\.venv\Scripts\activate
python -c "from app.core.config import settings; print('DB URL:', settings.database_url); print('JWT Secret:', settings.jwt_secret_key[:10] + '...')"
```
**Expected:** All environment variables loaded successfully, no validation errors

### 1.2 Database Connection
**Test:** Verify database connection works
```bash
python -c "from app.db.session import engine; print('Database connection successful')"
```
**Expected:** No connection errors

---

## 2. Alembic Migration Tests

### 2.1 Alembic Configuration
**Test:** Verify alembic.ini is properly configured
```bash
cd migrations
alembic current
```
**Expected:** Shows current revision without errors

### 2.2 Apply Migrations
**Test:** Apply the user role constraint fix migration
```bash
alembic upgrade head
```
**Expected:** Migration applies successfully, no errors

### 2.3 Verify Migration
**Test:** Check that user_role_check constraint is replaced with ck_user_role
```bash
# Check constraints in database
psql -U postgres -d Sensante -c "SELECT conname FROM pg_constraint WHERE conrelid = 'user'::regclass AND contype = 'c'"
```
**Expected:** Shows `ck_user_role` constraint, no `user_role_check`

---

## 3. Pagination Tests

### 3.1 Basic Pagination Test
**Test:** Verify pagination works on a simple endpoint
```bash
curl -X GET "http://localhost:8000/api/axes/?page=1&limit=5" \
  -H "accept: application/json"
```
**Expected:** JSON response with:
- `items`: list of axes (max 5)
- `total`: total count
- `page`: 1
- `limit`: 5
- `pages`: total pages

### 3.2 All Endpoints Pagination Test
Test pagination on all updated endpoints:

```bash
# Test each endpoint with pagination parameters
ENDPOINTS=(
  "axes" "bailleurs" "directeurs" "evenements" "financements"
  "partenaires" "projets" "publications" "datasets"
  "affiliations" "redactions" "supervisions" "responsables-axes"
  "partenariats-projets" "participations-projets" "publication-datasets"
  "telechargements" "inscriptions" "users" "chercheurs"
)

for endpoint in ${ENDPOINTS[@]}; do
  curl -s "http://localhost:8000/api/$endpoint/?page=1&limit=2" | jq '.items | length'
done
```
**Expected:** All endpoints return paginated responses with items array

### 3.3 Pagination Parameters Validation
**Test:** Invalid pagination parameters
```bash
# Negative page
curl -X GET "http://localhost:8000/api/axes/?page=-1&limit=5"

# Zero limit
curl -X GET "http://localhost:8000/api/axes/?page=1&limit=0"

# Very large limit
curl -X GET "http://localhost:8000/api/axes/?page=1&limit=10000"
```
**Expected:** Appropriate error handling or graceful defaults

### 3.4 Edge Cases
**Test:** Empty result set
```bash
curl -X GET "http://localhost:8000/api/axes/?page=999&limit=10"
```
**Expected:** `items: []`, `total: 0`, `pages: 0`

**Test:** Page beyond total pages
```bash
curl -X GET "http://localhost:8000/api/axes/?page=100&limit=10"
```
**Expected:** Returns empty items or last available page

---

## 4. Search Functionality Tests

### 4.1 Global Search
**Test:** Search across all entities
```bash
curl -X GET "http://localhost:8000/api/search/global/?query=climat" \
  -H "accept: application/json"
```
**Expected:** Returns results from chercheurs, publications, projets, axes, datasets

### 4.2 Entity-Specific Search
**Test:** Search within specific entities
```bash
# Search chercheurs
curl -X GET "http://localhost:8000/api/search/chercheurs/?nom=Diop" \
  -H "accept: application/json"

# Search publications
curl -X GET "http://localhost:8000/api/search/publications/?titre=sante&annee=2023" \
  -H "accept: application/json"

# Search axes (portails thematiques)
curl -X GET "http://localhost:8000/api/search/axes/?thematique=sante" \
  -H "accept: application/json"

# Search projets
curl -X GET "http://localhost:8000/api/search/projets/?titre=epidemiologie" \
  -H "accept: application/json"

# Search datasets
curl -X GET "http://localhost:8000/api/search/datasets/?titre=covid" \
  -H "accept: application/json"
```
**Expected:** Each endpoint returns paginated, filtered results

### 4.3 Search Pagination
**Test:** Pagination in search results
```bash
curl -X GET "http://localhost:8000/api/search/publications/?titre=test&page=1&limit=5" \
  -H "accept: application/json"
```
**Expected:** Paginated response with metadata

---

## 5. Role-Based Access Control Tests

### 5.1 Admin Role Update
**Test:** Update user to admin role (after constraint fix)
```sql
-- In pgAdmin or psql
UPDATE "user" SET role = 'admin' WHERE email = 'moussa.diop@ummisco.org';
```
**Expected:** No constraint violation error

### 5.2 Verify Admin Access
**Test:** Login as admin and access protected endpoints
```bash
# Get token for moussa.diop@ummisco.org (admin)
curl -X POST "http://localhost:8000/api/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "moussa.diop@ummisco.org", "password": "test123"}'

# Use token to access admin-only endpoint
TOKEN="your_token_here"
curl -X POST "http://localhost:8000/api/users/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"email": "new@test.com", "password": "pass123", "role": "chercheur"}'
```
**Expected:** 201 Created (or appropriate success code)

### 5.3 Chercheur Role Access
**Test:** Verify chercheur can access allowed endpoints
```bash
# Get token for a chercheur
curl -X POST "http://localhost:8000/api/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "awa.diop@ummisco.org", "password": "test123"}'

# Access chercheur-allowed endpoint
TOKEN="your_token_here"
curl -X GET "http://localhost:8000/api/chercheurs/" \
  -H "Authorization: Bearer $TOKEN"
```
**Expected:** 200 OK with paginated results

---

## 6. Performance Tests

### 6.1 Large Dataset Pagination
**Test:** Pagination performance with many records
```bash
# Time the response for a large dataset
curl -w "@curl-format.txt" -o /dev/null -s \
  "http://localhost:8000/api/publications/?page=1&limit=100"
```
**Expected:** Response time < 500ms

### 6.2 Concurrent Requests
**Test:** Handle multiple pagination requests simultaneously
```bash
# Use ab (Apache Bench) or similar tool
ab -n 100 -c 10 "http://localhost:8000/api/axes/?page=1&limit=10"
```
**Expected:** No errors, reasonable response times

---

## 7. Error Handling Tests

### 7.1 Invalid Token
**Test:** Access endpoint with invalid token
```bash
curl -X GET "http://localhost:8000/api/users/" \
  -H "Authorization: Bearer invalid_token"
```
**Expected:** 401 Unauthorized

### 7.2 Expired Token
**Test:** Access endpoint with expired token
```bash
# Create token with very short expiry, wait, then use it
# Or use an old token
curl -X GET "http://localhost:8000/api/users/" \
  -H "Authorization: Bearer old_expired_token"
```
**Expected:** 401 Unauthorized

### 7.3 Forbidden Access
**Test:** Non-admin tries to access admin-only endpoint
```bash
# Get chercheur token
TOKEN="chercheur_token_here"
curl -X POST "http://localhost:8000/api/users/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"email": "test@test.com", "password": "pass", "role": "chercheur"}'
```
**Expected:** 403 Forbidden (since get_admin_user requires admin or chercheur, this should work)

---

## 8. Data Integrity Tests

### 8.1 Verify All Models in Migration
**Test:** Check that all models are included in alembic env.py
```bash
grep -E "from app.models" migrations/env.py | wc -l
```
**Expected:** All 20+ models imported

### 8.2 Constraint Verification
**Test:** Verify user role constraint allows all expected roles
```bash
# Try to insert a user with each role
psql -U postgres -d Sensante -c \
  "INSERT INTO \"user\" (email, password_hash, role) VALUES ('test1@test.com', '\$2b\$12\$test', 'chercheur') ON CONFLICT DO NOTHING;"
psql -U postgres -d Sensante -c \
  "INSERT INTO \"user\" (email, password_hash, role) VALUES ('test2@test.com', '\$2b\$12\$test', 'directeur') ON CONFLICT DO NOTHING;"
psql -U postgres -d Sensante -c \
  "INSERT INTO \"user\" (email, password_hash, role) VALUES ('test3@test.com', '\$2b\$12\$test', 'partenaire') ON CONFLICT DO NOTHING;"
psql -U postgres -d Sensante -c \
  "INSERT INTO \"user\" (email, password_hash, role) VALUES ('test4@test.com', '\$2b\$12\$test', 'admin') ON CONFLICT DO NOTHING;"
```
**Expected:** All insertions succeed without constraint errors

---

## 9. API Documentation Tests

### 9.1 Swagger UI
**Test:** Access Swagger documentation
```bash
curl -X GET "http://localhost:8000/docs"
```
**Expected:** 200 OK, interactive Swagger UI

### 9.2 OpenAPI Schema
**Test:** Access OpenAPI schema
```bash
curl -X GET "http://localhost:8000/openapi.json"
```
**Expected:** 200 OK, valid JSON schema

---

## 10. Backward Compatibility Tests

### 10.1 Old Endpoints Without Pagination
**Test:** Verify old endpoints still work (backward compatibility)
```bash
# These should still work but return full lists
curl -X GET "http://localhost:8000/api/axes/"
```
**Expected:** Returns all items (pagination is additive, not breaking)

---

## Test Summary Checklist

| Category | Test | Status |
|----------|------|--------|
| Setup | Environment variables | ⬜ |
| Setup | Database connection | ⬜ |
| Alembic | Configuration | ⬜ |
| Alembic | Migration apply | ⬜ |
| Alembic | Constraint fix | ⬜ |
| Pagination | Basic functionality | ⬜ |
| Pagination | All endpoints | ⬜ |
| Pagination | Invalid parameters | ⬜ |
| Pagination | Edge cases | ⬜ |
| Search | Global search | ⬜ |
| Search | Entity-specific | ⬜ |
| Search | Pagination | ⬜ |
| RBAC | Admin role update | ⬜ |
| RBAC | Admin access | ⬜ |
| RBAC | Chercheur access | ⬜ |
| Performance | Large dataset | ⬜ |
| Performance | Concurrent requests | ⬜ |
| Error | Invalid token | ⬜ |
| Error | Expired token | ⬜ |
| Error | Forbidden access | ⬜ |
| Data | All models in migration | ⬜ |
| Data | Constraint verification | ⬜ |
| API Docs | Swagger UI | ⬜ |
| API Docs | OpenAPI schema | ⬜ |
| Compat | Backward compatibility | ⬜ |

---

## Known Issues & Fixes

### Issue 1: User Role Constraint
**Problem:** Database has `user_role_check` constraint that blocks 'admin' role
**Fix:** Created migration `20260604_fix_user_role_constraint.py` to replace with `ck_user_role` that allows 'admin'

### Issue 2: JWT Secret Key
**Problem:** Default JWT secret key is insecure
**Fix:** Already configured in .env with secure key

### Issue 3: Alembic Configuration
**Problem:** Missing alembic.ini file
**Fix:** Created alembic.ini with proper PostgreSQL connection

### Issue 4: Missing Pagination
**Problem:** Most endpoints returned full lists without pagination
**Fix:** Added PaginationParams dependency and PaginatedResponse to all GET / endpoints

---

## Rollback Plan

If issues are found:
1. **Database:** Use `alembic downgrade -1` to revert migration
2. **Code:** Git checkout to previous commit
3. **Data:** Restore from backup if needed

---

## Success Criteria

Phase 2 is considered complete when:
- ✅ All 24 route files have pagination implemented
- ✅ Alembic is configured and migrations can be applied
- ✅ User role constraint allows 'admin' role
- ✅ All search endpoints work with pagination
- ✅ All tests pass (or have known, documented issues)
- ✅ No breaking changes to existing functionality
