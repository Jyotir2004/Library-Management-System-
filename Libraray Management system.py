import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, timedelta
from database import Database

class LibraryManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize database
        self.db = Database()
        
        # Login check
        self.show_login()
        
    def show_login(self):
        """Show login window"""
        self.login_window = tk.Toplevel(self.root)
        self.login_window.title("Admin Login")
        self.login_window.geometry("400x250")
        self.login_window.transient(self.root)
        self.login_window.grab_set()
        
        # Center the login window
        self.login_window.update_idletasks()
        x = (self.login_window.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.login_window.winfo_screenheight() // 2) - (250 // 2)
        self.login_window.geometry(f"400x250+{x}+{y}")
        
        # Login frame
        login_frame = tk.Frame(self.login_window, bg='#f0f0f0')
        login_frame.pack(pady=50, padx=40)
        
        tk.Label(login_frame, text="Library Management System", 
                font=("Arial", 16, "bold"), bg='#f0f0f0').grid(row=0, column=0, columnspan=2, pady=10)
        
        tk.Label(login_frame, text="Username:", font=("Arial", 12), bg='#f0f0f0').grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.username_entry = tk.Entry(login_frame, font=("Arial", 12), width=20)
        self.username_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(login_frame, text="Password:", font=("Arial", 12), bg='#f0f0f0').grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.password_entry = tk.Entry(login_frame, font=("Arial", 12), width=20, show="*")
        self.password_entry.grid(row=2, column=1, padx=5, pady=5)
        
        button_frame = tk.Frame(login_frame, bg='#f0f0f0')
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        tk.Button(button_frame, text="Login", command=self.login, 
                 bg='#4CAF50', fg='white', font=("Arial", 12), width=10).pack(side='left', padx=5)
        tk.Button(button_frame, text="Exit", command=self.root.quit, 
                 bg='#f44336', fg='white', font=("Arial", 12), width=10).pack(side='left', padx=5)
        
        # Credentials info
        tk.Label(login_frame, text="Any username and password accepted", 
                font=("Arial", 10, "italic"), bg='#f0f0f0').grid(row=4, column=0, columnspan=2, pady=5)
        
        # Bind Enter key to login
        self.login_window.bind('<Return>', lambda event: self.login())
        
        # Focus on username field
        self.username_entry.focus()
        
    def login(self):
        """Authenticate admin login"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        if self.db.authenticate_admin(username, password):
            self.login_window.destroy()
            self.create_main_interface()
        else:
            messagebox.showerror("Error", "Invalid username or password")
            self.username_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
            self.username_entry.focus()
    
    def create_main_interface(self):
        """Create the main application interface"""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_books_tab()
        self.create_members_tab()
        self.create_transactions_tab()
        
        # Create menu bar
        self.create_menu_bar()
        
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
    
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo("About", 
                           "Library Management System\n\n"
                           "Version: 1.0\n"
                           "Developed with Python, Tkinter, and SQLite\n\n"
                           "Features:\n"
                           "• Book Management\n"
                           "• Member Management\n"
                           "• Issue/Return System\n"
                           "• Fine Calculation\n"
                           "• Dashboard Statistics")
    
    def create_dashboard_tab(self):
        """Create dashboard tab"""
        dashboard_frame = tk.Frame(self.notebook, bg='#f0f0f0')
        self.notebook.add(dashboard_frame, text="Dashboard")
        
        # Title
        tk.Label(dashboard_frame, text="Library Dashboard", 
                font=("Arial", 20, "bold"), bg='#f0f0f0').pack(pady=20)
        
        # Get statistics
        stats = self.db.get_dashboard_stats()
        
        # Statistics frame
        stats_frame = tk.Frame(dashboard_frame, bg='#f0f0f0')
        stats_frame.pack(pady=20)
        
        # Create stat cards
        cards = [
            ("Total Books", stats.get('total_books', 0), '#2196F3'),
            ("Available Books", stats.get('available_books', 0), '#4CAF50'),
            ("Issued Books", stats.get('issued_books', 0), '#FF9800'),
            ("Total Members", stats.get('total_members', 0), '#9C27B0'),
            ("Active Transactions", stats.get('active_transactions', 0), '#F44336')
        ]
        
        for i, (title, value, color) in enumerate(cards):
            card_frame = tk.Frame(stats_frame, bg=color, relief='raised', bd=2)
            card_frame.grid(row=i//3, column=i%3, padx=10, pady=10)
            
            tk.Label(card_frame, text=title, font=("Arial", 12), 
                    bg=color, fg='white').pack(pady=5)
            tk.Label(card_frame, text=str(value), font=("Arial", 24, "bold"), 
                    bg=color, fg='white').pack(pady=5)
        
        # Recent transactions
        tk.Label(dashboard_frame, text="Recent Transactions", 
                font=("Arial", 16, "bold"), bg='#f0f0f0').pack(pady=20)
        
        # Create treeview for recent transactions
        columns = ('Transaction ID', 'Book Title', 'Member Name', 'Issue Date', 'Status')
        self.recent_tree = ttk.Treeview(dashboard_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.recent_tree.heading(col, text=col)
            self.recent_tree.column(col, width=150)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(dashboard_frame, orient='vertical', command=self.recent_tree.yview)
        self.recent_tree.configure(yscrollcommand=scrollbar.set)
        
        self.recent_tree.pack(side='left', fill='both', expand=True, padx=(20, 0), pady=10)
        scrollbar.pack(side='right', fill='y', padx=(0, 20), pady=10)
        
        self.refresh_recent_transactions()
    
    def refresh_recent_transactions(self):
        """Refresh recent transactions in dashboard"""
        # Clear existing items
        for item in self.recent_tree.get_children():
            self.recent_tree.delete(item)
        
        # Get recent transactions
        transactions = self.db.get_all_transactions()[:10]  # Show last 10
        
        for transaction in transactions:
            self.recent_tree.insert('', 'end', values=(
                transaction[0],  # transaction_id
                transaction[7],  # book title
                transaction[8],  # member name
                transaction[3],  # issue_date
                transaction[6]   # status
            ))
    
    def create_books_tab(self):
        """Create books management tab"""
        books_frame = tk.Frame(self.notebook, bg='#f0f0f0')
        self.notebook.add(books_frame, text="Books")
        
        # Left frame for form
        left_frame = tk.Frame(books_frame, bg='#f0f0f0')
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        tk.Label(left_frame, text="Book Management", 
                font=("Arial", 16, "bold"), bg='#f0f0f0').pack(pady=10)
        
        # Book form
        form_frame = tk.Frame(left_frame, bg='#f0f0f0')
        form_frame.pack(pady=10)
        
        # Book ID (for update/delete)
        tk.Label(form_frame, text="Book ID:", font=("Arial", 10), bg='#f0f0f0').grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.book_id_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.book_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Title:", font=("Arial", 10), bg='#f0f0f0').grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.title_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.title_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Author:", font=("Arial", 10), bg='#f0f0f0').grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.author_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.author_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Genre:", font=("Arial", 10), bg='#f0f0f0').grid(row=3, column=0, sticky='w', padx=5, pady=5)
        self.genre_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.genre_entry.grid(row=3, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Quantity:", font=("Arial", 10), bg='#f0f0f0').grid(row=4, column=0, sticky='w', padx=5, pady=5)
        self.quantity_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.quantity_entry.grid(row=4, column=1, padx=5, pady=5)
        
        # Buttons
        button_frame = tk.Frame(left_frame, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Add Book", command=self.add_book, 
                 bg='#4CAF50', fg='white', font=("Arial", 10), width=12).grid(row=0, column=0, padx=5, pady=2)
        tk.Button(button_frame, text="Update Book", command=self.update_book, 
                 bg='#2196F3', fg='white', font=("Arial", 10), width=12).grid(row=0, column=1, padx=5, pady=2)
        tk.Button(button_frame, text="Delete Book", command=self.delete_book, 
                 bg='#f44336', fg='white', font=("Arial", 10), width=12).grid(row=1, column=0, padx=5, pady=2)
        tk.Button(button_frame, text="Clear Form", command=self.clear_book_form, 
                 bg='#FF9800', fg='white', font=("Arial", 10), width=12).grid(row=1, column=1, padx=5, pady=2)
        
        # Search
        search_frame = tk.Frame(left_frame, bg='#f0f0f0')
        search_frame.pack(pady=10)
        
        tk.Label(search_frame, text="Search:", font=("Arial", 10), bg='#f0f0f0').pack(side='left', padx=5)
        self.book_search_entry = tk.Entry(search_frame, font=("Arial", 10), width=20)
        self.book_search_entry.pack(side='left', padx=5)
        tk.Button(search_frame, text="Search", command=self.search_books, 
                 bg='#9C27B0', fg='white', font=("Arial", 10)).pack(side='left', padx=5)
        tk.Button(search_frame, text="Show All", command=self.refresh_books, 
                 bg='#607D8B', fg='white', font=("Arial", 10)).pack(side='left', padx=5)
        
        # Right frame for books list
        right_frame = tk.Frame(books_frame, bg='#f0f0f0')
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Books treeview
        columns = ('Book ID', 'Title', 'Author', 'Genre', 'Quantity', 'Available')
        self.books_tree = ttk.Treeview(right_frame, columns=columns, show='headings')
        
        for col in columns:
            self.books_tree.heading(col, text=col)
            self.books_tree.column(col, width=100)
        
        # Scrollbar
        books_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.books_tree.yview)
        self.books_tree.configure(yscrollcommand=books_scrollbar.set)
        
        self.books_tree.pack(side='left', fill='both', expand=True)
        books_scrollbar.pack(side='right', fill='y')
        
        # Bind double click to fill form
        self.books_tree.bind('<Double-1>', self.on_book_double_click)
        
        # Refresh books
        self.refresh_books()
    
    def create_members_tab(self):
        """Create members management tab"""
        members_frame = tk.Frame(self.notebook, bg='#f0f0f0')
        self.notebook.add(members_frame, text="Members")
        
        # Left frame for form
        left_frame = tk.Frame(members_frame, bg='#f0f0f0')
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        tk.Label(left_frame, text="Member Management", 
                font=("Arial", 16, "bold"), bg='#f0f0f0').pack(pady=10)
        
        # Member form
        form_frame = tk.Frame(left_frame, bg='#f0f0f0')
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Member ID:", font=("Arial", 10), bg='#f0f0f0').grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.member_id_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.member_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Name:", font=("Arial", 10), bg='#f0f0f0').grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.member_name_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.member_name_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Contact:", font=("Arial", 10), bg='#f0f0f0').grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.member_contact_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.member_contact_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Email:", font=("Arial", 10), bg='#f0f0f0').grid(row=3, column=0, sticky='w', padx=5, pady=5)
        self.member_email_entry = tk.Entry(form_frame, font=("Arial", 10), width=20)
        self.member_email_entry.grid(row=3, column=1, padx=5, pady=5)
        
        # Buttons
        button_frame = tk.Frame(left_frame, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Add Member", command=self.add_member, 
                 bg='#4CAF50', fg='white', font=("Arial", 10), width=12).grid(row=0, column=0, padx=5, pady=2)
        tk.Button(button_frame, text="Update Member", command=self.update_member, 
                 bg='#2196F3', fg='white', font=("Arial", 10), width=12).grid(row=0, column=1, padx=5, pady=2)
        tk.Button(button_frame, text="Delete Member", command=self.delete_member, 
                 bg='#f44336', fg='white', font=("Arial", 10), width=12).grid(row=1, column=0, padx=5, pady=2)
        tk.Button(button_frame, text="Clear Form", command=self.clear_member_form, 
                 bg='#FF9800', fg='white', font=("Arial", 10), width=12).grid(row=1, column=1, padx=5, pady=2)
        
        # Right frame for members list
        right_frame = tk.Frame(members_frame, bg='#f0f0f0')
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Members treeview
        columns = ('Member ID', 'Name', 'Contact', 'Email')
        self.members_tree = ttk.Treeview(right_frame, columns=columns, show='headings')
        
        for col in columns:
            self.members_tree.heading(col, text=col)
            self.members_tree.column(col, width=120)
        
        # Scrollbar
        members_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.members_tree.yview)
        self.members_tree.configure(yscrollcommand=members_scrollbar.set)
        
        self.members_tree.pack(side='left', fill='both', expand=True)
        members_scrollbar.pack(side='right', fill='y')
        
        # Bind double click to fill form
        self.members_tree.bind('<Double-1>', self.on_member_double_click)
        
        # Refresh members
        self.refresh_members()
    
    def create_transactions_tab(self):
        """Create transactions tab"""
        transactions_frame = tk.Frame(self.notebook, bg='#f0f0f0')
        self.notebook.add(transactions_frame, text="Transactions")
        
        # Left frame for issue/return
        left_frame = tk.Frame(transactions_frame, bg='#f0f0f0')
        left_frame.pack(side='left', fill='y', padx=10, pady=10)
        
        tk.Label(left_frame, text="Issue/Return Books", 
                font=("Arial", 16, "bold"), bg='#f0f0f0').pack(pady=10)
        
        # Issue book frame
        issue_frame = tk.LabelFrame(left_frame, text="Issue Book", font=("Arial", 12, "bold"), bg='#f0f0f0')
        issue_frame.pack(pady=10, padx=10, fill='x')
        
        tk.Label(issue_frame, text="Book ID:", font=("Arial", 10), bg='#f0f0f0').grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.issue_book_id_entry = tk.Entry(issue_frame, font=("Arial", 10), width=15)
        self.issue_book_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(issue_frame, text="Member ID:", font=("Arial", 10), bg='#f0f0f0').grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.issue_member_id_entry = tk.Entry(issue_frame, font=("Arial", 10), width=15)
        self.issue_member_id_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(issue_frame, text="Issue Date:", font=("Arial", 10), bg='#f0f0f0').grid(row=2, column=0, sticky='w', padx=5, pady=5)
        self.issue_date_entry = tk.Entry(issue_frame, font=("Arial", 10), width=15)
        self.issue_date_entry.grid(row=2, column=1, padx=5, pady=5)
        self.issue_date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        tk.Label(issue_frame, text="Due Date:", font=("Arial", 10), bg='#f0f0f0').grid(row=3, column=0, sticky='w', padx=5, pady=5)
        self.due_date_entry = tk.Entry(issue_frame, font=("Arial", 10), width=15)
        self.due_date_entry.grid(row=3, column=1, padx=5, pady=5)
        self.due_date_entry.insert(0, (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%d'))
        
        tk.Button(issue_frame, text="Issue Book", command=self.issue_book, 
                 bg='#4CAF50', fg='white', font=("Arial", 10), width=12).grid(row=4, column=0, columnspan=2, pady=10)
        
        # Return book frame
        return_frame = tk.LabelFrame(left_frame, text="Return Book", font=("Arial", 12, "bold"), bg='#f0f0f0')
        return_frame.pack(pady=10, padx=10, fill='x')
        
        tk.Label(return_frame, text="Transaction ID:", font=("Arial", 10), bg='#f0f0f0').grid(row=0, column=0, sticky='w', padx=5, pady=5)
        self.return_transaction_id_entry = tk.Entry(return_frame, font=("Arial", 10), width=15)
        self.return_transaction_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(return_frame, text="Return Date:", font=("Arial", 10), bg='#f0f0f0').grid(row=1, column=0, sticky='w', padx=5, pady=5)
        self.return_date_entry = tk.Entry(return_frame, font=("Arial", 10), width=15)
        self.return_date_entry.grid(row=1, column=1, padx=5, pady=5)
        self.return_date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        tk.Button(return_frame, text="Return Book", command=self.return_book, 
                 bg='#2196F3', fg='white', font=("Arial", 10), width=12).grid(row=2, column=0, columnspan=2, pady=10)
        
        # Right frame for transactions list
        right_frame = tk.Frame(transactions_frame, bg='#f0f0f0')
        right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # Transactions treeview
        columns = ('Transaction ID', 'Book Title', 'Member Name', 'Issue Date', 'Due Date', 'Return Date', 'Fine', 'Status')
        self.transactions_tree = ttk.Treeview(right_frame, columns=columns, show='headings')
        
        for col in columns:
            self.transactions_tree.heading(col, text=col)
            self.transactions_tree.column(col, width=100)
        
        # Scrollbar
        transactions_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.transactions_tree.yview)
        self.transactions_tree.configure(yscrollcommand=transactions_scrollbar.set)
        
        self.transactions_tree.pack(side='left', fill='both', expand=True)
        transactions_scrollbar.pack(side='right', fill='y')
        
        # Refresh transactions
        self.refresh_transactions()
    
    # Book Management Methods
    def add_book(self):
        """Add a new book"""
        title = self.title_entry.get()
        author = self.author_entry.get()
        genre = self.genre_entry.get()
        quantity = self.quantity_entry.get()
        
        if not title or not author or not quantity:
            messagebox.showerror("Error", "Please fill in all required fields")
            return
        
        try:
            quantity = int(quantity)
            if quantity <= 0:
                messagebox.showerror("Error", "Quantity must be greater than 0")
                return
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a number")
            return
        
        if self.db.add_book(title, author, genre, quantity):
            messagebox.showinfo("Success", "Book added successfully")
            self.clear_book_form()
            self.refresh_books()
        else:
            messagebox.showerror("Error", "Failed to add book")
    
    def update_book(self):
        """Update book details"""
        book_id = self.book_id_entry.get()
        title = self.title_entry.get()
        author = self.author_entry.get()
        genre = self.genre_entry.get()
        quantity = self.quantity_entry.get()
        
        if not book_id or not title or not author or not quantity:
            messagebox.showerror("Error", "Please fill in all fields including Book ID")
            return
        
        try:
            book_id = int(book_id)
            quantity = int(quantity)
            if quantity <= 0:
                messagebox.showerror("Error", "Quantity must be greater than 0")
                return
        except ValueError:
            messagebox.showerror("Error", "Book ID and Quantity must be numbers")
            return
        
        if self.db.update_book(book_id, title, author, genre, quantity):
            messagebox.showinfo("Success", "Book updated successfully")
            self.clear_book_form()
            self.refresh_books()
        else:
            messagebox.showerror("Error", "Failed to update book")
    
    def delete_book(self):
        """Delete a book"""
        book_id = self.book_id_entry.get()
        
        if not book_id:
            messagebox.showerror("Error", "Please enter Book ID")
            return
        
        try:
            book_id = int(book_id)
        except ValueError:
            messagebox.showerror("Error", "Book ID must be a number")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this book?"):
            if self.db.delete_book(book_id):
                messagebox.showinfo("Success", "Book deleted successfully")
                self.clear_book_form()
                self.refresh_books()
            else:
                messagebox.showerror("Error", "Cannot delete book with active transactions")
    
    def search_books(self):
        """Search books"""
        search_term = self.book_search_entry.get()
        
        if not search_term:
            messagebox.showerror("Error", "Please enter search term")
            return
        
        books = self.db.search_books(search_term)
        
        # Clear treeview
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)
        
        # Add search results
        for book in books:
            self.books_tree.insert('', 'end', values=book)
    
    def refresh_books(self):
        """Refresh books list"""
        books = self.db.get_all_books()
        
        # Clear treeview
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)
        
        # Add books
        for book in books:
            self.books_tree.insert('', 'end', values=book)
    
    def clear_book_form(self):
        """Clear book form"""
        self.book_id_entry.delete(0, tk.END)
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END)
    
    def on_book_double_click(self, event):
        """Fill form with selected book data"""
        selection = self.books_tree.selection()
        if selection:
            item = self.books_tree.item(selection[0])
            values = item['values']
            
            self.book_id_entry.delete(0, tk.END)
            self.book_id_entry.insert(0, values[0])
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, values[1])
            self.author_entry.delete(0, tk.END)
            self.author_entry.insert(0, values[2])
            self.genre_entry.delete(0, tk.END)
            self.genre_entry.insert(0, values[3])
            self.quantity_entry.delete(0, tk.END)
            self.quantity_entry.insert(0, values[4])
    
    # Member Management Methods
    def add_member(self):
        """Add a new member"""
        name = self.member_name_entry.get()
        contact = self.member_contact_entry.get()
        email = self.member_email_entry.get()
        
        if not name:
            messagebox.showerror("Error", "Please enter member name")
            return
        
        if self.db.add_member(name, contact, email):
            messagebox.showinfo("Success", "Member added successfully")
            self.clear_member_form()
            self.refresh_members()
        else:
            messagebox.showerror("Error", "Failed to add member")
    
    def update_member(self):
        """Update member details"""
        member_id = self.member_id_entry.get()
        name = self.member_name_entry.get()
        contact = self.member_contact_entry.get()
        email = self.member_email_entry.get()
        
        if not member_id or not name:
            messagebox.showerror("Error", "Please fill in all fields including Member ID")
            return
        
        try:
            member_id = int(member_id)
        except ValueError:
            messagebox.showerror("Error", "Member ID must be a number")
            return
        
        if self.db.update_member(member_id, name, contact, email):
            messagebox.showinfo("Success", "Member updated successfully")
            self.clear_member_form()
            self.refresh_members()
        else:
            messagebox.showerror("Error", "Failed to update member")
    
    def delete_member(self):
        """Delete a member"""
        member_id = self.member_id_entry.get()
        
        if not member_id:
            messagebox.showerror("Error", "Please enter Member ID")
            return
        
        try:
            member_id = int(member_id)
        except ValueError:
            messagebox.showerror("Error", "Member ID must be a number")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this member?"):
            if self.db.delete_member(member_id):
                messagebox.showinfo("Success", "Member deleted successfully")
                self.clear_member_form()
                self.refresh_members()
            else:
                messagebox.showerror("Error", "Cannot delete member with active transactions")
    
    def refresh_members(self):
        """Refresh members list"""
        members = self.db.get_all_members()
        
        # Clear treeview
        for item in self.members_tree.get_children():
            self.members_tree.delete(item)
        
        # Add members
        for member in members:
            self.members_tree.insert('', 'end', values=member)
    
    def clear_member_form(self):
        """Clear member form"""
        self.member_id_entry.delete(0, tk.END)
        self.member_name_entry.delete(0, tk.END)
        self.member_contact_entry.delete(0, tk.END)
        self.member_email_entry.delete(0, tk.END)
    
    def on_member_double_click(self, event):
        """Fill form with selected member data"""
        selection = self.members_tree.selection()
        if selection:
            item = self.members_tree.item(selection[0])
            values = item['values']
            
            self.member_id_entry.delete(0, tk.END)
            self.member_id_entry.insert(0, values[0])
            self.member_name_entry.delete(0, tk.END)
            self.member_name_entry.insert(0, values[1])
            self.member_contact_entry.delete(0, tk.END)
            self.member_contact_entry.insert(0, values[2])
            self.member_email_entry.delete(0, tk.END)
            self.member_email_entry.insert(0, values[3])
    
    # Transaction Methods
    def issue_book(self):
        """Issue a book to a member"""
        book_id = self.issue_book_id_entry.get()
        member_id = self.issue_member_id_entry.get()
        issue_date = self.issue_date_entry.get()
        due_date = self.due_date_entry.get()
        
        if not book_id or not member_id or not issue_date or not due_date:
            messagebox.showerror("Error", "Please fill in all fields")
            return
        
        try:
            book_id = int(book_id)
            member_id = int(member_id)
        except ValueError:
            messagebox.showerror("Error", "Book ID and Member ID must be numbers")
            return
        
        if self.db.issue_book(book_id, member_id, issue_date, due_date):
            messagebox.showinfo("Success", "Book issued successfully")
            self.clear_issue_form()
            self.refresh_transactions()
            self.refresh_dashboard_stats()
        else:
            messagebox.showerror("Error", "Failed to issue book. Book may not be available.")
    
    def return_book(self):
        """Return a book"""
        transaction_id = self.return_transaction_id_entry.get()
        return_date = self.return_date_entry.get()
        
        if not transaction_id or not return_date:
            messagebox.showerror("Error", "Please fill in all fields")
            return
        
        try:
            transaction_id = int(transaction_id)
        except ValueError:
            messagebox.showerror("Error", "Transaction ID must be a number")
            return
        
        fine = self.db.return_book(transaction_id, return_date)
        
        if fine is not False:
            if fine > 0:
                messagebox.showinfo("Success", f"Book returned successfully. Late fine: Rs. {fine:.2f}")
            else:
                messagebox.showinfo("Success", "Book returned successfully. No fine.")
            self.clear_return_form()
            self.refresh_transactions()
            self.refresh_dashboard_stats()
        else:
            messagebox.showerror("Error", "Failed to return book. Invalid transaction ID.")
    
    def refresh_transactions(self):
        """Refresh transactions list"""
        transactions = self.db.get_all_transactions()
        
        # Clear treeview
        for item in self.transactions_tree.get_children():
            self.transactions_tree.delete(item)
        
        # Add transactions
        for transaction in transactions:
            self.transactions_tree.insert('', 'end', values=(
                transaction[0],  # transaction_id
                transaction[7],  # book title
                transaction[8],  # member name
                transaction[3],  # issue_date
                transaction[4],  # due_date
                transaction[5] or '-',  # return_date
                f"Rs. {transaction[6]:.2f}" if transaction[6] > 0 else '-',  # fine
                transaction[9]  # status
            ))
    
    def clear_issue_form(self):
        """Clear issue form"""
        self.issue_book_id_entry.delete(0, tk.END)
        self.issue_member_id_entry.delete(0, tk.END)
        self.issue_date_entry.delete(0, tk.END)
        self.issue_date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        self.due_date_entry.delete(0, tk.END)
        self.due_date_entry.insert(0, (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%d'))
    
    def clear_return_form(self):
        """Clear return form"""
        self.return_transaction_id_entry.delete(0, tk.END)
        self.return_date_entry.delete(0, tk.END)
        self.return_date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
    
    def refresh_dashboard_stats(self):
        """Refresh dashboard statistics"""
        # This would typically update the dashboard tab
        # For simplicity, we'll just refresh the recent transactions
        if hasattr(self, 'recent_tree'):
            self.refresh_recent_transactions()
    
    def __del__(self):
        """Cleanup when application closes"""
        if hasattr(self, 'db'):
            self.db.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryManagementSystem(root)
    root.mainloop()
