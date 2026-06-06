# UMMISCO Backend - Phase 2 Potential Bugs & Issues

## Critical Issues (Must Fix)

### 1. User Role Constraint Mismatch
**Status:** FIXED (Migration created)
**File:** Database constraint `user_role_check`
**Impact:** HIGH - Blocks admin role assignment
**Description:** 
The database has a check constraint named `user_role_check` that doesn't allow 'admin' role. The SQLAlchemy model defines `ck_user_role` that DOES allow 'admin'. This causes constraint violation errors when trying to update a user to admin role.

**Error Message:**
```
ERROR: la nouvelle ligne de la relation « user » viole la contrainte de vérification « user_role_check »
SQL state: 23514
Detail: La ligne en échec contient (4, moussa.diop@ummisco.org, $2b$12$TiiRwgUFNeUhdjL0SgI3JeyIiTDo0YOecgP7p5dHo367MQ.vqdSfq, admin, t, null).
```

**Root Cause:** The original database schema had a constraint that excluded 'admin' role, while the model was updated to include it.

**Fix Applied:** Created migration `20260604_fix_user_role_constraint.py` that:
1. Drops the old `user_role_check` constraint
2. Creates new `ck_user_role` constraint allowing: 'chercheur', 'directeur', 'partenaire', 'admin'

**Action Required:** Run `alembic upgrade head` to apply the migration.

---

## Medium Priority Issues

### 2. Pagination with Complex Queries
**Status:** POTENTIAL ISSUE
**File:** All route files with pagination
**Impact:** MEDIUM - May cause performance issues
**Description:** 
The pagination utility `PaginatedResponse.from_query()` counts all items first (`query.count()`), then applies offset/limit. For large tables with complex joins, this could be inefficient.

**Example:**
```python
# In pagination.py
total = query.count()  # First query - counts all
items = query.offset(offset).limit(limit).all()  # Second query - fetches page
```

**Potential Impact:** 
- Slow performance on large datasets
- Inconsistent counts if data changes between count and fetch

**Recommended Fix:** Consider using `len(items)` for simple cases, or implement cached counts for large datasets.

---

### 3. Missing Indexes for Pagination
**Status:** POTENTIAL PERFORMANCE ISSUE
**File:** Database schema
**Impact:** MEDIUM - Slow pagination on large tables
**Description:** 
Pagination with `OFFSET` can be slow on large tables without proper indexes. The current schema may lack indexes on frequently paginated columns.

**Affected Tables:**
- user
- chercheur
- publication
- projet
- dataset
- axe

**Recommended Fix:** Add indexes on:
- Primary keys (already done)
- Foreign keys used in joins
- Frequently filtered columns (nom, titre, etc.)

---

### 4. JWT Token Security
**Status:** ADDRESSED IN .env
**File:** app/core/config.py
**Impact:** MEDIUM - Security risk with default keys
**Description:** 
The config validates JWT secret keys, rejecting insecure defaults. However, if someone manually sets a weak key in .env, it could be accepted.

**Current Validation:**
```python
@field_validator('jwt_secret_key')
def validate_jwt_secret_key(cls, v: str) -> str:
    if v == "change-this-secret-key" or v == "secret" or len(v) < 32:
        raise ValueError(...)
```

**Issue:** Only checks for specific strings and length, not entropy.

**Recommended Fix:** Add stronger validation (check entropy, not just length).

---

## Low Priority Issues

### 5. Pagination Default Values
**Status:** CURRENT
**File:** app/core/pagination.py
**Impact:** LOW - UX concern
**Description:** 
Default pagination values are:
- page: 1
- limit: 10

**Potential Issues:**
- Some frontend frameworks expect 0-based pagination
- Limit of 10 may be too small/large for some use cases

**Recommendation:** Make configurable via settings, or add API documentation.

---

### 6. Search Query Performance
**Status:** POTENTIAL
**File:** app/api/routes/search.py
**Impact:** LOW - May be slow with ILIKE on large text fields
**Description:** 
Search endpoints use `ilike` with wildcards:
```python
Chercheur.nom_complet.ilike(f"%{query}%")
```

**Potential Issues:**
- Full table scans on large tables
- No index usage with leading wildcards

**Recommended Fix:** 
1. Add full-text search indexes
2. Consider using PostgreSQL `tsvector` for better search performance
3. Add rate limiting to search endpoints

---

### 7. Concurrent Modification in Pagination
**Status:** THEORETICAL
**File:** app/core/pagination.py
**Impact:** LOW - Edge case
**Description:** 
If data changes between `count()` and `fetch()` calls, pagination metadata may be inconsistent.

**Example Scenario:**
1. User requests page 1 with limit 10
2. System counts 100 items (total=100, pages=10)
3. Before fetch, 5 items are deleted
4. System returns 10 items but metadata says total=100, pages=10

**Recommended Fix:** 
- Use transaction isolation
- Or accept the inconsistency (common in web apps)
- Or use keyset pagination instead of offset

---

### 8. Missing Pagination on Single-Item Endpoints
**Status:** NOT A BUG - By design
**File:** All routes with GET /{id}
**Impact:** LOW - N/A
**Description:** 
Single-item endpoints (GET /{id}) don't have pagination, which is correct. However, some endpoints return lists for specific queries without pagination.

**Examples:**
- GET /partenariats-projets/{partenaire_id}/{projet_id}
- GET /publication-datasets/{publication_id}/{dataset_id}

**Note:** These are correct - they return single items, not lists.

---

## Code Quality Issues

### 9. Duplicate Imports in Routes
**Status:** MINOR
**File:** Multiple route files
**Impact:** LOW - Code style
**Description:** 
Some route files import both the model class and repository functions, but only use the repository. The model import is unnecessary.

**Example:**
```python
from app.models.bailleur import Bailleur  # Unused in some files
from app.repository.bailleur_repository import get_bailleurs
```

**Recommended Fix:** Remove unused imports.

---

### 10. Inconsistent Error Messages
**Status:** MINOR
**File:** app/api/deps.py
**Impact:** LOW - UX
**Description:** 
Error messages in role validation are inconsistent:
- `get_admin_user`: "Accès réservé aux administrateurs ou chercheurs"
- `get_chercheur_user`: "Accès réservé aux chercheurs"
- `get_superviseur_user`: "Accès réservé aux superviseurs"

**Recommendation:** Standardize error messages across all validators.

---

### 11. Missing Type Hints in Pagination Utility
**Status:** MINOR
**File:** app/core/pagination.py
**Impact:** LOW - Maintainability
**Description:** 
The `from_query` classmethod could have better type hints for the generic type T.

**Current:**
```python
@classmethod
def from_query(cls, query, page: int = 1, limit: int = 10):
```

**Suggested:**
```python
@classmethod
def from_query(cls, query: Query[T], page: int = 1, limit: int = 10) -> "PaginatedResponse[T]":
```

---

## Configuration Issues

### 12. Connection Pool Settings
**Status:** CONFIGURED
**File:** app/db/session.py
**Impact:** LOW - Performance tuning
**Description:** 
Connection pool settings may need adjustment for production:
```python
pool_size=20
max_overflow=10
pool_pre_ping=True
pool_recycle=3600
echo_pool=True  # Should be False in production
```

**Recommendations:**
- Set `echo_pool=False` in production
- Tune pool_size and max_overflow based on expected load
- Consider connection timeout settings

---

### 13. CORS Middleware Configuration
**Status:** PRESENT
**File:** app/main.py
**Impact:** LOW - Security
**Description:** 
CORS middleware is added but configuration should be reviewed for production:
- Current: Likely allows all origins (default)
- Production: Should restrict to known frontend domains

**Recommended Fix:** Configure allowed origins explicitly.

---

## Database Schema Issues

### 14. Model vs Database Sync
**Status:** POTENTIAL
**File:** All model files
**Impact:** MEDIUM - Data integrity
**Description:** 
The SQLAlchemy models should exactly match the database schema. Any drift could cause issues.

**Check:** Compare model constraints with database constraints for all tables.

**Recommended Action:** 
1. Run `alembic revision --autogenerate` to detect differences
2. Review and apply any generated migrations

---

### 15. Missing Cascading Deletes
**Status:** SCHEMA DESIGN
**File:** Model relationships
**Impact:** MEDIUM - Orphaned records
**Description:** 
Some relationships may not have `ondelete='CASCADE'` configured, which could leave orphaned records.

**Example:** If a Chercheur is deleted, their Affiliations might remain.

**Recommended Fix:** Review all foreign key relationships and add appropriate `ondelete` behavior.

---

## Testing Issues

### 16. No Unit Tests for Pagination
**Status:** MISSING
**File:** tests/ (if exists)
**Impact:** MEDIUM - Code reliability
**Description:** 
No automated unit tests exist for pagination functionality. Manual testing only.

**Recommended Fix:** Add pytest tests for:
- Pagination utility functions
- Route pagination behavior
- Edge cases (empty pages, large limits, etc.)

---

### 17. No Integration Tests
**Status:** MISSING
**File:** tests/ (if exists)
**Impact:** MEDIUM - System reliability
**Description:** 
No integration tests verify that all components work together correctly.

**Recommended Fix:** Add integration tests for:
- Full request/response cycles
- Authentication + pagination combinations
- Database state changes

---

## Security Issues

### 18. SQL Injection in Search
**Status:** PROTECTED
**File:** app/api/routes/search.py
**Impact:** LOW - SQLAlchemy protects
**Description:** 
Search endpoints use SQLAlchemy's parameter binding, which prevents SQL injection:
```python
Chercheur.nom_complet.ilike(f"%{query}%")
```

**Note:** SQLAlchemy escapes the `%` characters properly, so this is safe. However, for extra safety, consider using:
```python
Chercheur.nom_complet.ilike("%" + query + "%")
```

---

### 19. Rate Limiting Missing
**Status:** NOT IMPLEMENTED
**File:** All routes
**Impact:** MEDIUM - DoS risk
**Description:** 
No rate limiting on API endpoints. Search endpoints in particular could be abused.

**Recommended Fix:** Add rate limiting middleware for:
- Search endpoints
- Authentication endpoints
- All write operations

---

## Deployment Issues

### 20. Virtual Environment Activation
**Status:** USER ISSUE
**File:** N/A
**Impact:** LOW - Development only
**Description:** 
User was having issues activating the virtual environment in PowerShell:
```
source .venv/Scripts/activate  # Unix syntax doesn't work
.\.venv\Scripts\activate  # Windows syntax works
```

**Note:** This is a development environment issue, not a code bug.

---

## Summary Table

| # | Issue | Severity | Status | File | Action Required |
|---|-------|----------|--------|------|------------------|
| 1 | User Role Constraint | HIGH | ✅ FIXED | DB | Run migration |
| 2 | Pagination Performance | MEDIUM | ⚠️ POTENTIAL | pagination.py | Monitor |
| 3 | Missing Indexes | MEDIUM | ⚠️ POTENTIAL | Schema | Add indexes |
| 4 | JWT Validation | MEDIUM | ✅ ADDRESSED | config.py | Improve validation |
| 5 | Pagination Defaults | LOW | ⚠️ MINOR | pagination.py | Make configurable |
| 6 | Search Performance | LOW | ⚠️ POTENTIAL | search.py | Optimize |
| 7 | Concurrent Modification | LOW | ⚠️ THEORETICAL | pagination.py | Accept or fix |
| 8 | Single-Item Pagination | LOW | ✅ NOT A BUG | routes | N/A |
| 9 | Duplicate Imports | LOW | ⚠️ MINOR | routes | Cleanup |
| 10 | Inconsistent Errors | LOW | ⚠️ MINOR | deps.py | Standardize |
| 11 | Type Hints | LOW | ⚠️ MINOR | pagination.py | Improve |
| 12 | Pool Settings | LOW | ⚠️ CONFIG | session.py | Tune for prod |
| 13 | CORS Configuration | LOW | ⚠️ CONFIG | main.py | Configure |
| 14 | Model/DB Sync | MEDIUM | ⚠️ CHECK | All models | Verify |
| 15 | Missing Cascades | MEDIUM | ⚠️ SCHEMA | Models | Add ondelete |
| 16 | No Unit Tests | MEDIUM | ⚠️ MISSING | tests/ | Add tests |
| 17 | No Integration Tests | MEDIUM | ⚠️ MISSING | tests/ | Add tests |
| 18 | SQL Injection | LOW | ✅ SAFE | search.py | N/A |
| 19 | Rate Limiting | MEDIUM | ⚠️ MISSING | middleware | Add |
| 20 | VENV Activation | LOW | ⚠️ USER | N/A | Documentation |

---

## Immediate Action Items

1. **CRITICAL:** Run the user role constraint migration:
   ```bash
   cd ummisco
   .\.venv\Scripts\activate
   cd migrations
   alembic upgrade head
   ```

2. **RECOMMENDED:** Add indexes for frequently paginated columns:
   ```sql
   CREATE INDEX IF NOT EXISTS idx_chercheur_nom ON chercheur(nom_complet);
   CREATE INDEX IF NOT EXISTS idx_publication_titre ON publication(titre);
   CREATE INDEX IF NOT EXISTS idx_projet_titre ON projet(titre);
   CREATE INDEX IF NOT EXISTS idx_axe_nom ON axe(nom);
   ```

3. **RECOMMENDED:** Review and configure production settings:
   - Connection pool parameters
   - CORS allowed origins
   - Rate limiting

---

## Monitoring Recommendations

After deployment, monitor:
- Database query performance (especially pagination count queries)
- API response times
- Error rates on paginated endpoints
- Memory usage (connection pool)
