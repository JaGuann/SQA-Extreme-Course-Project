# Test backend
import pytest
from Backend import Backend
from Account import Account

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

def test_find_account(backend):
    assert backend._find_account("admin01") == Account("AA", "admin01", 0.0)
    assert backend._find_account("notuser") == None

def test_write_out_files(backend):
    # Test write_out_files() returns true if no problems while writing out new Current User Accounts, new Available Games, and new Games Collection files
    assert backend.write_out_files() == True

def test_check_negative_balances(backend):
    # Test check_negative_balances() returns false if applying transactions won't result in a negative accounts balance 
    assert backend.check_negative_balances("") == False
    assert backend.check_negative_balances("05        fulluser        seller01      1.00") == False
    assert backend.check_negative_balances("05        fulluserlongersellname01      1.00") == False
    assert backend.check_negative_balances("05        fulluser        seller01     51.00") == True
    assert backend.check_negative_balances("04           Spiderman         seller01      fulluser 015.00") == False
    assert backend.check_negative_balances("04           Spidermanlongerselllname01      fulluser 015.00") == False
    assert backend.check_negative_balances("04           Spiderman         seller01      fulluser 101.00") == True
                   
def test_check_unique_usernames(backend):
    # Test check_unique_usernames() returns true if usernmae is unique
    assert backend.check_unique_usernames("fulluser02") == True
    assert backend.check_unique_usernames("fulluser") == False
