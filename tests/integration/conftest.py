import sys
import os
from pathlib import Path
from unittest.mock import MagicMock, patch
import pytest
from bson import ObjectId

# Add project root to Python path FIRST
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# Set environment variables BEFORE any imports
os.environ['MONGODB_URI'] = 'mongodb://localhost:27017/test_db'
os.environ['SECRET_KEY'] = 'test_secret_key_for_integration_tests'
os.environ['FLASK_ENV'] = 'testing'
os.environ['TESTING'] = 'true'


def _create_mock_db():
    """Create the mock database"""
    mock_db = MagicMock()
    collections = ['courses', 'activities', 'users', 'submissions', 'students']
    
    for collection in collections:
        mock_db[collection].find_one = MagicMock(return_value=None)
        mock_db[collection].find = MagicMock(return_value=[])
        mock_db[collection].insert_one = MagicMock(return_value=MagicMock(inserted_id=ObjectId()))
        mock_db[collection].insert_many = MagicMock(return_value=MagicMock(inserted_ids=[ObjectId()]))
        mock_db[collection].update_one = MagicMock(return_value=MagicMock(modified_count=1))
        mock_db[collection].update_many = MagicMock(return_value=MagicMock(modified_count=1))
        mock_db[collection].delete_one = MagicMock(return_value=MagicMock(deleted_count=1))
        mock_db[collection].delete_many = MagicMock(return_value=MagicMock(deleted_count=1))
        mock_db[collection].count_documents = MagicMock(return_value=0)
    
    return mock_db


def _create_mock_database_service():
    """Create mock DatabaseService class and instance that prevents MongoDB connections"""
    mock_db = _create_mock_db()
    
    class MockDatabaseService:
        """Mock DatabaseService that never connects to real MongoDB"""
        db = mock_db  # Class attribute
        
        def __init__(self, *args, **kwargs):
            """Initialize without connecting to MongoDB"""
            self.db = mock_db
            self.client = MagicMock()
            self._db = mock_db
            self._client = MagicMock()  # Mock the _client attribute too
            # Don't call _ensure_connection or _connect
        
        def _ensure_connection(self):
            """Mock connection check - always succeeds without connecting"""
            pass
        
        def _connect(self):
            """Mock connect - does nothing"""
            pass
        
        def get_collection(self, name):
            """Get a collection from the mock database"""
            # Don't call _ensure_connection
            return mock_db[name]
        
        def find_one(self, collection_name, query):
            """Mock find_one operation"""
            return mock_db[collection_name].find_one(query)
        
        def find_many(self, collection_name, query=None, **kwargs):
            """Mock find_many operation"""
            if query is None:
                query = {}
            return mock_db[collection_name].find(query)
        
        def insert_one(self, collection_name, document):
            """Mock insert_one operation"""
            return mock_db[collection_name].insert_one(document)
        
        def update_one(self, collection_name, query, update):
            """Mock update_one operation"""
            return mock_db[collection_name].update_one(query, update)
        
        def delete_one(self, collection_name, query):
            """Mock delete_one operation"""
            return mock_db[collection_name].delete_one(query)
        
        def count_documents(self, collection_name, query=None):
            """Mock count_documents operation"""
            if query is None:
                query = {}
            return mock_db[collection_name].count_documents(query)
    
    # Create a singleton instance
    mock_instance = MockDatabaseService()
    
    return MockDatabaseService, mock_instance, mock_db


# Global variables
_mock_db = None
_mock_db_service_class = None
_mock_db_service_instance = None
_patcher_class = None
_patcher_instance = None


def pytest_configure(config):
    """
    Configure pytest - patch DatabaseService AND db_service BEFORE any imports
    This runs before test collection starts
    """
    global _mock_db, _mock_db_service_class, _mock_db_service_instance
    global _patcher_class, _patcher_instance
    
    config.addinivalue_line(
        "markers", "integration: mark test as integration test (uses mocked database)"
    )
    
    print("\n" + "="*70)
    print("Integration Test Environment Setup")
    print("="*70)
    
    # Create mock DatabaseService class and instance
    _mock_db_service_class, _mock_db_service_instance, _mock_db = _create_mock_database_service()
    
    # Patch 1: DatabaseService class
    _patcher_class = patch('services.db_service.DatabaseService', _mock_db_service_class)
    _patcher_class.start()
    print("✓ DatabaseService class patched")
    
    # Patch 2: db_service singleton instance
    _patcher_instance = patch('services.db_service.db_service', _mock_db_service_instance)
    _patcher_instance.start()
    print("✓ db_service singleton patched")
    
    print("✓ MongoDB connections will be mocked")
    print("="*70 + "\n")


def pytest_unconfigure(config):
    """Clean up patches after all tests complete"""
    global _patcher_class, _patcher_instance
    
    if _patcher_instance:
        _patcher_instance.stop()
    if _patcher_class:
        _patcher_class.stop()
    
    print("\n" + "="*70)
    print("Integration Test Environment Cleanup Complete")
    print("="*70 + "\n")


@pytest.fixture(scope='session', autouse=True)
def setup_integration_tests():
    """Session-level setup message"""
    print("\n" + "="*60)
    print("Integration Test Session Started")
    print("✓ All MongoDB operations will use mocked database")
    print("="*60 + "\n")
    
    yield
    
    print("\n" + "="*60)
    print("Integration Test Session Ended")
    print("="*60 + "\n")


@pytest.fixture(scope='function')
def mock_db():
    """Get the mock database for function-level tests"""
    global _mock_db
    
    # Reset mocks for each test to ensure test isolation
    if _mock_db:
        collections = ['courses', 'activities', 'users', 'submissions', 'students']
        for collection in collections:
            # Reset mock calls
            _mock_db[collection].find_one.reset_mock()
            _mock_db[collection].find.reset_mock()
            _mock_db[collection].insert_one.reset_mock()
            _mock_db[collection].insert_many.reset_mock()
            _mock_db[collection].update_one.reset_mock()
            _mock_db[collection].update_many.reset_mock()
            _mock_db[collection].delete_one.reset_mock()
            _mock_db[collection].count_documents.reset_mock()
            
            # Reset default return values
            _mock_db[collection].find_one.return_value = None
            _mock_db[collection].find.return_value = []
    
    return _mock_db


@pytest.fixture(scope='function')
def app():
    """Create Flask app for testing with mocked database"""
    try:
        # Import app AFTER DatabaseService and db_service are patched
        from app import create_app
        
        # Create app with testing config
        test_app = create_app('testing')
        test_app.config.update({
            'TESTING': True,
            'WTF_CSRF_ENABLED': False,
            'SECRET_KEY': 'test_secret_key',
            'SERVER_NAME': 'localhost.localdomain'
        })
        
        return test_app
    except Exception as e:
        import traceback
        error_detail = traceback.format_exc()
        
        # Check if it's a MongoDB connection error
        if 'Connection refused' in str(e) or 'ServerSelectionTimeoutError' in str(e):
            pytest.fail(
                f"MongoDB connection attempted despite mocking!\n"
                f"Error: {e}\n\n"
                f"This means the patch didn't work. The issue is in:\n"
                f"{error_detail}\n\n"
                f"Likely causes:\n"
                f"1. A service is instantiated at module level\n"
                f"2. A new DatabaseService instance is created somewhere\n"
                f"3. The patch path is incorrect\n"
            )
        else:
            pytest.fail(f"Failed to create app: {e}\n\nFull traceback:\n{error_detail}")


@pytest.fixture
def client(app):
    """Create test client"""
    with app.app_context():
        yield app.test_client()


@pytest.fixture
def authenticated_client(client, mock_db):
    """Create authenticated teacher client"""
    teacher_id = ObjectId()
    
    with client.session_transaction() as session:
        session['user_id'] = str(teacher_id)
        session['role'] = 'teacher'
        session['_fresh'] = True
    
    # Configure mock to return this user when queried
    mock_db['users'].find_one.return_value = {
        '_id': teacher_id,
        'username': 'teacher_test',
        'email': 'teacher@example.com',
        'role': 'teacher'
    }
    
    return client


@pytest.fixture
def authenticated_student_client(client, mock_db):
    """Create authenticated student client"""
    student_id = ObjectId()
    
    with client.session_transaction() as session:
        session['user_id'] = str(student_id)
        session['role'] = 'student'
        session['_fresh'] = True
    
    # Configure mock to return this user when queried
    mock_db['users'].find_one.return_value = {
        '_id': student_id,
        'username': 'student_test',
        'email': 'student@example.com',
        'role': 'student',
        'student_id': 'STU001'
    }
    
    return client


@pytest.fixture
def sample_course(mock_db):
    """Create a sample course"""
    course_id = ObjectId()
    teacher_id = ObjectId()
    
    course = {
        '_id': course_id,
        'name': 'Test Course',
        'description': 'A test course for integration testing',
        'code': 'TEST101',
        'teacher_id': teacher_id,
        'students': [],
        'is_active': True
    }
    
    mock_db['courses'].find_one.return_value = course
    mock_db['courses'].find.return_value = [course]
    
    return course


@pytest.fixture
def sample_activity(mock_db, sample_course):
    """Create a sample activity"""
    activity_id = ObjectId()
    
    activity = {
        '_id': activity_id,
        'course_id': sample_course['_id'],
        'title': 'Test Activity',
        'description': 'A test activity',
        'activity_type': 'poll',
        'content': {
            'question': 'What is your favorite color?',
            'options': ['Red', 'Blue', 'Green', 'Yellow']
        },
        'is_active': True
    }
    
    mock_db['activities'].find_one.return_value = activity
    mock_db['activities'].find.return_value = [activity]
    
    return activity


@pytest.fixture
def sample_student(mock_db):
    """Create a sample student"""
    student_id = ObjectId()
    
    student = {
        '_id': student_id,
        'username': 'test_student',
        'email': 'student@test.com',
        'role': 'student',
        'student_id': 'TEST001'
    }
    
    return student