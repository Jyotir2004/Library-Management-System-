# Library Management System

A comprehensive Library Management System built with Python, Tkinter, and SQLite database.

## Features

### 📚 Book Management
- Add new books with details (Title, Author, Genre, Quantity)
- Update existing book information
- Delete books (with safety checks for active transactions)
- Search books by title or author
- View all books in a tabular format

### 👥 Member Management
- Add new members with contact information
- Update member details
- Delete members (with safety checks for active transactions)
- View complete member list
- Search and filter members

### 📖 Issue & Return System
- Issue books to members with automatic due date calculation
- Set custom issue and due dates
- Return books with automatic fine calculation
- Fine calculation: Rs. 5 per day for late returns
- Track all transactions with status

### 🎯 Dashboard
- Real-time statistics display
- Total books, available books, issued books
- Total members and active transactions
- Recent transactions overview
- Colorful statistics cards

### 🔐 Security
- Simple admin login system (username: admin, any password accepted)
- Username-based authentication for easy access

### 🖥️ User Interface
- Modern Tkinter GUI with ttk widgets
- Tabbed interface for easy navigation
- Treeview for displaying records
- Form validation and error handling
- Confirmation dialogs for destructive actions
- Responsive layout

## Requirements

- Python 3.6 or higher
- tkinter (usually comes with Python)
- sqlite3 (usually comes with Python)

## Installation

1. Clone or download the project files
2. Navigate to the project directory
3. Run the application:

```bash
python library_management_system.py
```

## Database Setup

The application automatically creates an SQLite database (`library.db`) on first run with the following tables:

- **books**: Stores book information
- **members**: Stores member details
- **transactions**: Tracks book issue/return records
- **admin**: Stores admin login credentials

## Usage

### Login
1. Start the application
2. Enter username: admin
3. Enter any password (any password will be accepted)
4. Click "Login" to access the system

### Managing Books
1. Go to the "Books" tab
2. Fill in the form to add new books
3. Use "Search" to find specific books
4. Double-click on any book in the list to populate the form for editing
5. Use "Clear Form" to reset input fields

### Managing Members
1. Go to the "Members" tab
2. Add new members with their details
3. Double-click on any member to edit their information
4. Delete members only when they have no active transactions

### Issuing Books
1. Go to the "Transactions" tab
2. Enter Book ID and Member ID
3. Issue date defaults to today, due date to 14 days
4. Click "Issue Book" to complete the transaction

### Returning Books
1. In the "Transactions" tab, find the Transaction ID
2. Enter the Transaction ID in the return section
3. Return date defaults to today
4. System automatically calculates and displays any late fine

## File Structure

```
library-management-system/
├── database.py                    # Database operations and models
├── library_management_system.py    # Main application GUI
├── README.md                      # This file
└── library.db                     # SQLite database (created automatically)
```

## Database Schema

### Books Table
- `book_id` (INTEGER PRIMARY KEY)
- `title` (TEXT NOT NULL)
- `author` (TEXT NOT NULL)
- `genre` (TEXT)
- `quantity` (INTEGER DEFAULT 1)
- `available_quantity` (INTEGER DEFAULT 1)

### Members Table
- `member_id` (INTEGER PRIMARY KEY)
- `name` (TEXT NOT NULL)
- `contact` (TEXT)
- `email` (TEXT)

### Transactions Table
- `transaction_id` (INTEGER PRIMARY KEY)
- `book_id` (INTEGER)
- `member_id` (INTEGER)
- `issue_date` (TEXT)
- `due_date` (TEXT)
- `return_date` (TEXT)
- `fine` (REAL DEFAULT 0.0)
- `status` (TEXT DEFAULT 'issued')

### Admin Table
- `id` (INTEGER PRIMARY KEY)
- `username` (TEXT UNIQUE NOT NULL)
- `password` (TEXT NOT NULL)

## Fine Calculation

- Late returns are charged at **Rs. 5 per day**
- Fine is calculated from the day after the due date
- Fine is displayed when returning a book
- Fine amount is stored in the transaction record

## Error Handling

The application includes comprehensive error handling:
- Form validation for required fields
- Data type validation (numeric fields)
- Database operation error handling
- User-friendly error messages
- Confirmation dialogs for destructive operations

## Security Features

- Admin authentication required
- Prevents deletion of books/members with active transactions
- Input validation to prevent SQL injection
- Safe database operations

## Troubleshooting

### Common Issues

1. **Database not found**: The database is created automatically on first run
2. **Login failed**: Use username "admin" with any password
3. **Book not issuing**: Check if the book has available quantity
4. **Member deletion failed**: Ensure member has no active transactions

### Tips

- Always double-click on records to populate forms for editing
- Use the "Clear Form" button to reset input fields
- Check the Dashboard for quick statistics
- Use the search functionality to quickly find books

## Future Enhancements

Potential features to add:
- Barcode/QR code support
- Email notifications for due dates
- Advanced reporting and analytics
- Multi-user support with different roles
- Backup and restore functionality
- Import/Export data functionality

## Support

For any issues or questions, please check the troubleshooting section or review the code comments for detailed explanations of each function.

---

**Note**: This application is designed for educational purposes and demonstrates fundamental concepts of database management, GUI development, and software architecture patterns.
