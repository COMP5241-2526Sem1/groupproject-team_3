"""
Fixtures for performance tests
"""
import pytest
import sys
import os

# Add project root to path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
sys.path.insert(0, project_root)


@pytest.fixture(autouse=True)
def cleanup_performance_data(test_db):
    """Clean up performance test data after each test"""
    yield
    
    # Cleanup users
    test_db['users'].delete_many({
        'username': {'$regex': '^perf_'}
    })
    
    # Cleanup courses
    test_db['courses'].delete_many({
        'code': {'$regex': '^PERF'}
    })
    
    print("\n[CLEANUP] Performance test data cleaned up")


@pytest.fixture
def performance_metrics():
    """Fixture to collect and report performance metrics"""
    metrics = {
        'start_time': None,
        'end_time': None,
        'operations': []
    }
    
    def record_operation(name, duration):
        metrics['operations'].append({
            'name': name,
            'duration': duration
        })
    
    metrics['record'] = record_operation
    yield metrics
    
    # Print summary
    if metrics['operations']:
        print("\n[METRICS] Performance Summary:")
        for op in metrics['operations']:
            print(f"  {op['name']}: {op['duration']:.3f}s")