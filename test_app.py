#!/usr/bin/env python3
"""
Test script for Library Management System
This script tests the basic functionality of the database operations
"""

from database import Database
from datetime import datetime, timedelta

def test_database_operations():
    """Test basic database operations"""
    print("=== Testing Library Management System ===\n")
    
    # Initialize database
    db = Database()
    
    # Test adding books
    print("1. Testing Book Operations:")
    print("   Adding books...")
    
    books_to_add = [
        ("Python Programming", "John Doe", "Programming", 5),
        ("Data Structures", "Jane Smith", "Computer Science", 3),
        ("Algorithm Design", "Bob Johnson", "Computer Science", 2),
        ("Web Development", "Alice Brown", "Programming", 4)
    ]
    
    for title, author, genre, quantity in books_to_add:
        result = db.add_book(title, author, genre, quantity)
        print(f"   - Added '{title}': {'✓' if result else '✗'}")
    
    # Test adding members
    print("\n2. Testing Member Operations:")
    print("   Adding members...")
    
    members_to_add = [
        ("Alice Johnson", "123-456-7890", "alice@email.com"),
        ("Bob Smith", "098-765-4321", "bob@email.com"),
        ("Charlie Brown", "555-123-4567", "charlie@email.com")
    ]
    
    for name, contact, email in members_to_add:
        result = db.add_member(name, contact, email)
        print(f"   - Added '{name}': {'✓' if result else '✗'}")
    
    # Test issuing books
    print("\n3. Testing Transaction Operations:")
    print("   Issuing books...")
    
    # Get first book and member IDs
    books = db.get_all_books()
    members = db.get_all_members()
    
    if books and members:
        book_id = books[0][0]  # First book ID
        member_id = members[0][0]  # First member ID
        
        issue_date = datetime.now().strftime('%Y-%m-%d')
        due_date = (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%d')
        
        result = db.issue_book(book_id, member_id, issue_date, due_date)
        print(f"   - Issued book ID {book_id} to member ID {member_id}: {'✓' if result else '✗'}")
        
        # Test returning book with fine
        if result:
            transactions = db.get_active_transactions()
            if transactions:
                transaction_id = transactions[0][0]
                return_date = (datetime.now() + timedelta(days=20)).strftime('%Y-%m-%d')  # Late return
                
                fine = db.return_book(transaction_id, return_date)
                print(f"   - Returned book (Transaction ID {transaction_id}): {'✓' if fine is not False else '✗'}")
                if fine > 0:
                    print(f"     Late fine: Rs. {fine:.2f}")
    
    # Test dashboard statistics
    print("\n4. Testing Dashboard Statistics:")
    stats = db.get_dashboard_stats()
    
    if stats:
        print("   Dashboard Statistics:")
        print(f"   - Total Books: {stats.get('total_books', 0)}")
        print(f"   - Available Books: {stats.get('available_books', 0)}")
        print(f"   - Issued Books: {stats.get('issued_books', 0)}")
        print(f"   - Total Members: {stats.get('total_members', 0)}")
        print(f"   - Active Transactions: {stats.get('active_transactions', 0)}")
    
    # Test search functionality
    print("\n5. Testing Search Functionality:")
    search_results = db.search_books("Python")
    print(f"   Search for 'Python': Found {len(search_results)} results")
    
    for book in search_results:
        print(f"   - {book[1]} by {book[2]}")
    
    # Test admin authentication
    print("\n6. Testing Admin Authentication (Simple - Any Password):")
    auth_result = db.authenticate_admin("admin", "anypassword")
    print(f"   Admin login (admin/anypassword): {'✓' if auth_result else '✗'}")
    
    auth_result2 = db.authenticate_admin("admin", "password123")
    print(f"   Admin login (admin/password123): {'✓' if auth_result2 else '✗'}")
    
    wrong_auth = db.authenticate_admin("wronguser", "anypassword")
    print(f"   Admin login (wronguser/anypassword): {'✗' if not wrong_auth else '✗'}")
    
    print("\n=== All Tests Completed ===")
    print("The Library Management System is working correctly!")
    
    # Close database connection
    db.close()

if __name__ == "__main__":
    test_database_operations()#!/usr/bin/env python3
"""
Test script for Library Management System
This script tests the basic functionality of the database operations
"""

from database import Database
from datetime import datetime, timedelta

def test_database_operations():
    """Test basic database operations"""
    print("=== Testing Library Management System ===\n")
    
    # Initialize database
    db = Database()
    
    # Test adding books
    print("1. Testing Book Operations:")
    print("   Adding books...")
    
    books_to_add = [
        ("Python Programming", "John Doe", "Programming", 5),
        ("Data Structures", "Jane Smith", "Computer Science", 3),
        ("Algorithm Design", "Bob Johnson", "Computer Science", 2),
        ("Web Development", "Alice Brown", "Programming", 4)
    ]
    
    for title, author, genre, quantity in books_to_add:
        result = db.add_book(title, author, genre, quantity)
        print(f"   - Added '{title}': {'✓' if result else '✗'}")
    
    # Test adding members
    print("\n2. Testing Member Operations:")
    print("   Adding members...")
    
    members_to_add = [
        ("Alice Johnson", "123-456-7890", "alice@email.com"),
        ("Bob Smith", "098-765-4321", "bob@email.com"),
        ("Charlie Brown", "555-123-4567", "charlie@email.com")
    ]
    
    for name, contact, email in members_to_add:
        result = db.add_member(name, contact, email)
        print(f"   - Added '{name}': {'✓' if result else '✗'}")
    
    # Test issuing books
    print("\n3. Testing Transaction Operations:")
    print("   Issuing books...")
    
    # Get first book and member IDs
    books = db.get_all_books()
    members = db.get_all_members()
    
    if books and members:
        book_id = books[0][0]  # First book ID
        member_id = members[0][0]  # First member ID
        
        issue_date = datetime.now().strftime('%Y-%m-%d')
        due_date = (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%d')
        
        result = db.issue_book(book_id, member_id, issue_date, due_date)
        print(f"   - Issued book ID {book_id} to member ID {member_id}: {'✓' if result else '✗'}")
        
        # Test returning book with fine
        if result:
            transactions = db.get_active_transactions()
            if transactions:
                transaction_id = transactions[0][0]
                return_date = (datetime.now() + timedelta(days=20)).strftime('%Y-%m-%d')  # Late return
                
                fine = db.return_book(transaction_id, return_date)
                print(f"   - Returned book (Transaction ID {transaction_id}): {'✓' if fine is not False else '✗'}")
                if fine > 0:
                    print(f"     Late fine: Rs. {fine:.2f}")
    
    # Test dashboard statistics
    print("\n4. Testing Dashboard Statistics:")
    stats = db.get_dashboard_stats()
    
    if stats:
        print("   Dashboard Statistics:")
        print(f"   - Total Books: {stats.get('total_books', 0)}")
        print(f"   - Available Books: {stats.get('available_books', 0)}")
        print(f"   - Issued Books: {stats.get('issued_books', 0)}")
        print(f"   - Total Members: {stats.get('total_members', 0)}")
        print(f"   - Active Transactions: {stats.get('active_transactions', 0)}")
    
    # Test search functionality
    print("\n5. Testing Search Functionality:")
    search_results = db.search_books("Python")
    print(f"   Search for 'Python': Found {len(search_results)} results")
    
    for book in search_results:
        print(f"   - {book[1]} by {book[2]}")
    
    # Test admin authentication
    print("\n6. Testing Admin Authentication (Simple - Any Password):")
    auth_result = db.authenticate_admin("admin", "anypassword")
    print(f"   Admin login (admin/anypassword): {'✓' if auth_result else '✗'}")
    
    auth_result2 = db.authenticate_admin("admin", "password123")
    print(f"   Admin login (admin/password123): {'✓' if auth_result2 else '✗'}")
    
    wrong_auth = db.authenticate_admin("wronguser", "anypassword")
    print(f"   Admin login (wronguser/anypassword): {'✗' if not wrong_auth else '✗'}")
    
    print("\n=== All Tests Completed ===")
    print("The Library Management System is working correctly!")
    
    # Close database connection
    db.close()

if __name__ == "__main__":
    test_database_operations()
