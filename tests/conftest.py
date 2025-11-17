"""
Root conftest for pytest fixtures shared across all test modules
"""
import pytest
import sys
import os
from bson import ObjectId
import threading
import time
from werkzeug.serving import make_server

# Add project root to Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)


@pytest.fixture(scope='function')
def test_db():
    """Provide a clean test database for each test"""
    from services.db_service import DatabaseService
    
    db_service = DatabaseService()
    db_service._ensure_connection()
    db = db_service.db
    
    if db is None:
        pytest.skip("Database connection not available")
    
    yield db
    
    # Cleanup: Remove test data
    collections_to_clean = ['users', 'courses', 'activities', 'submissions']
    for collection in collections_to_clean:
        db[collection].delete_many({
            '$or': [
                {'username': {'$regex': '^(test_|perf_|security_)'}},
                {'code': {'$regex': '^(TEST|PERF|SEC)'}},
                {'email': {'$regex': '@(test|perf|integration|security)\\.'}},
            ]
        })


@pytest.fixture(scope='function')
def test_client():
    """Provide Flask test client"""
    from app import create_app
    
    app = create_app()
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.test_client() as client:
        with app.app_context():
            yield client


@pytest.fixture(scope='function')
def live_server():
    """Start a live Flask server for threading tests"""
    from app import create_app
    
    app = create_app()
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    # Find an available port
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(('', 0))
    port = sock.getsockname()[1]
    sock.close()
    
    server = make_server('127.0.0.1', port, app, threaded=True)
    
    # Server info
    class ServerInfo:
        def url(self):
            return f'http://127.0.0.1:{port}'
    
    server_info = ServerInfo()
    
    # Start server in background thread
    thread = threading.Thread(target=server.serve_forever)
    thread.daemon = True
    thread.start()
    
    # Wait for server to be ready
    time.sleep(1)
    
    print(f"\n[FIXTURE] Live server started at {server_info.url()}")
    
    yield server_info
    
    # Shutdown server
    server.shutdown()
    print(f"[FIXTURE] Live server stopped")