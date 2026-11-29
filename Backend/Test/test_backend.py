# Test backend
import pytest
from Backend import Backend

@pytest.fixture
def backend():
    return Backend()

def test_merge_daily_transactions(backend):
    # Test merge_daily_transactions() returns true if no problems while merging
    assert backend.merge_daily_transactions() == True
    
def test_read_old_files(backend):
    # Test read_old_files() returns true if no problems reading old files into lists
    assert backend.read_old_files() == True

def test_apply_transactions(backend):
    # Test apply_transactions() returns true if no problems while applying transactions
    assert backend.apply_transactions() == True

def test_write_out_files(backend):
    # Test write_out_files() returns true if no problems while writing out new Current User Accounts, new Available Games, and new Games Collection files
    assert backend.write_out_files() == True

def test_check_negative_balances(backend):
    # Test check_negative_balances() returns false if applying transactions won't result in a negative accounts balance 
    assert backend.check_negative_balances("05        fulluser        seller01      1.00") == False

def test_check_unique_usernames(backend):
    # Test check_unique_usernames() returns true if usernmae is unique
    assert backend.check_unique_usernames("fulluser02") == True