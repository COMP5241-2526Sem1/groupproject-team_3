"""
Verify system test prerequisites
"""
import sys
import os

# Add project root to Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
sys.path.insert(0, project_root)

def verify_setup():
    print("\n" + "=" * 60)
    print("SYSTEM TEST SETUP VERIFICATION")
    print("=" * 60 + "\n")
    
    # Import database service
    try:
        from services.db_service import DatabaseService
        print("✓ DatabaseService imported")
    except Exception as e:
        print(f"✗ Failed to import DatabaseService: {e}")
        return False
    
    # Get database instance and ensure connection
    try:
        db_service = DatabaseService()
        
        # Ensure connection is established
        db_service._ensure_connection()
        
        db = db_service.db
        
        if db is None:
            print("✗ Database connection is None")
            print("  Check .env file and MONGODB_URI")
            return False
        
        # Test connection
        db.command('ping')
        print(f"✓ Database connected: {db.name}")
        
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        print("\nTroubleshooting:")
        print("  1. Check .env file exists and has MONGODB_URI")
        print("  2. Verify MongoDB Atlas connection")
        print("  3. Check IP whitelist in MongoDB Atlas")
        import traceback
        traceback.print_exc()
        return False
    
    print("\nChecking test accounts...")
    
    # Check student
    try:
        student = db['users'].find_one({'username': 'student_demo'})
        if student:
            print(f"✓ Student account: {student['username']} (role: {student.get('role')})")
        else:
            print("✗ Student account 'student_demo' not found")
            print("  Creating student account...")
            from werkzeug.security import generate_password_hash
            from bson import ObjectId
            db['users'].insert_one({
                '_id': ObjectId(),
                'username': 'student_demo',
                'password': generate_password_hash('student123'),
                'email': 'student@test.com',
                'role': 'student',
                'student_id': '20231234'
            })
            print("✓ Student account created")
    except Exception as e:
        print(f"✗ Error checking student: {e}")
        return False
    
    # Check teacher
    try:
        teacher = db['users'].find_one({'username': 'teacher_demo'})
        if teacher:
            print(f"✓ Teacher account: {teacher['username']} (role: {teacher.get('role')})")
        else:
            print("✗ Teacher account 'teacher_demo' not found")
            print("  Creating teacher account...")
            from werkzeug.security import generate_password_hash
            from bson import ObjectId
            db['users'].insert_one({
                '_id': ObjectId(),
                'username': 'teacher_demo',
                'password': generate_password_hash('teacher123'),
                'email': 'teacher@test.com',
                'role': 'teacher'
            })
            print("✓ Teacher account created")
            teacher = db['users'].find_one({'username': 'teacher_demo'})
    except Exception as e:
        print(f"✗ Error checking teacher: {e}")
        return False
    
    # Check courses
    try:
        course_count = db['courses'].count_documents({})
        print(f"\nCourses in database: {course_count}")
        
        if course_count == 0:
            print("⚠ No courses found - creating sample course...")
            teacher = db['users'].find_one({'role': 'teacher'})
            if teacher:
                from bson import ObjectId
                db['courses'].insert_one({
                    '_id': ObjectId(),
                    'name': 'System Test Course',
                    'description': 'A test course for system testing',
                    'teacher_id': teacher['_id'],
                    'students': [],
                    'code': 'SYS101'
                })
                print("✓ Sample course created")
        else:
            courses = list(db['courses'].find().limit(3))
            print("\nSample courses:")
            for course in courses:
                print(f"  - {course.get('name')} (ID: {course['_id']})")
    except Exception as e:
        print(f"✗ Error checking courses: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print("✓ System test prerequisites verified")
    print("\nNext steps:")
    print("  1. Start Flask: python app.py")
    print("  2. Run tests: pytest tests/system/ -v -s\n")
    return True

if __name__ == "__main__":
    try:
        success = verify_setup()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Error during verification: {e}")
        print("\nTroubleshooting:")
        print("  1. Check .env file exists and has MONGODB_URI")
        print("  2. Verify MongoDB Atlas connection")
        print("  3. Run: python seed_database.py\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)