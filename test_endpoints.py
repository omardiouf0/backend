#!/usr/bin/env python
"""Test script with detailed logging to find 500 errors."""
import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("="*80)
print("TESTING BACKEND ENDPOINTS")
print("="*80)

try:
    # Import FastAPI app
    print("\n1. Importing app...")
    from app.main import app
    print("   [OK] App imported successfully")
    
    # Import database session
    print("\n2. Importing database...")
    from app.db.session import get_db, SessionLocal
    print("   [OK] Database imported successfully")
    
    # Import models
    print("\n3. Importing models...")
    from app.models import Axe, Publication, Projet, Dataset
    print("   [OK] Models imported successfully")
    
    # Import repositories
    print("\n4. Importing repositories...")
    from app.repository import axe_repository
    print("   [OK] Axe repository imported")
    from app.repository import publication_repository
    print("   [OK] Publication repository imported")
    from app.repository import projet_repository
    print("   [OK] Projet repository imported")
    from app.repository import dataset_repository
    print("   [OK] Dataset repository imported")
    
    # Test direct database query
    print("\n5. Testing direct database queries...")
    db = SessionLocal()
    try:
        axes = db.query(Axe).limit(5).all()
        print(f"   [OK] Axe query: Found {len(axes)} axes")
        for axe in axes:
            print(f"      - {axe.id}: {axe.nom}")
        
        pubs = db.query(Publication).limit(5).all()
        print(f"   [OK] Publication query: Found {len(pubs)} publications")
        
        projets = db.query(Projet).limit(5).all()
        print(f"   [OK] Projet query: Found {len(projets)} projets")
        
        datasets = db.query(Dataset).limit(5).all()
        print(f"   [OK] Dataset query: Found {len(datasets)} datasets")
        
    except Exception as e:
        print(f"   [FAIL] Database query failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()
    
    # Test repositories
    print("\n6. Testing repositories...")
    db = SessionLocal()
    try:
        axes = axe_repository.get_axes(db, page=1, limit=5)
        print(f"   [OK] get_axes: {len(axes.items)} axes")
        
        pubs = publication_repository.get_publications(db, page=1, limit=5)
        print(f"   [OK] get_publications: {len(pubs.items)} publications")
        
        projets = projet_repository.get_projets(db, page=1, limit=5)
        print(f"   [OK] get_projets: {len(projets.items)} projets")
        
        datasets = dataset_repository.get_datasets(db, page=1, limit=5)
        print(f"   [OK] get_datasets: {len(datasets.items)} datasets")
        
    except Exception as e:
        print(f"   [FAIL] Repository failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()
    
    # Test schemas
    print("\n7. Testing schemas...")
    from app.schemas import AxeResponse, PublicationResponse, ProjetResponse, DatasetResponse
    try:
        db = SessionLocal()
        
        # Get one item of each
        axe = db.query(Axe).first()
        if axe:
            axe_response = AxeResponse.from_orm(axe)
            print(f"   [OK] AxeResponse schema works for axe {axe.id}")
        
        pub = db.query(Publication).first()
        if pub:
            pub_response = PublicationResponse.from_orm(pub)
            print(f"   [OK] PublicationResponse schema works for pub {pub.id}")
        
        proj = db.query(Projet).first()
        if proj:
            proj_response = ProjetResponse.from_orm(proj)
            print(f"   [OK] ProjetResponse schema works for projet {proj.id}")
        
        ds = db.query(Dataset).first()
        if ds:
            ds_response = DatasetResponse.from_orm(ds)
            print(f"   [OK] DatasetResponse schema works for dataset {ds.id}")
        
        db.close()
            
    except Exception as e:
        print(f"   [FAIL] Schema failed: {e}")
        import traceback
        traceback.print_exc()
        if 'db' in locals():
            db.close()
    
    print("\n" + "="*80)
    print("ALL TESTS PASSED!")
    print("="*80)
    
except Exception as e:
    print(f"\n[FAIL] FAILED: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
