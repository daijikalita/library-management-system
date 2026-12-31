import tkinter as tk
from tkinter import ttk, messagebox

class LibraryDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("LIBRARY MANAGEMENT SYSTEM")
        self.root.geometry("1260x720")
        self.root.configure(bg="#F1F5F9")
        self.root.minsize(1100, 650)

        # CBSE Classes 9, 10, 11, 12 AI & Computer Science Book Catalog
        self.books = [
            # Class 9
            {"id": "B001", "title": "Artificial Intelligence - Class 9 (Code 417)", "author": "CBSE / NCERT", "type": "AI (Class 9)", "status": "Available", "issued_to": "-", "shelf": "Shelf A-1"},
            {"id": "B002", "title": "Essentials of Artificial Intelligence - Class 9", "author": "Preeti Arora", "type": "AI (Class 9)", "status": "Available", "issued_to": "-", "shelf": "Shelf A-1"},
            # Class 10
            {"id": "B003", "title": "Artificial Intelligence - Class 10 (Code 417)", "author": "CBSE / NCERT", "type": "AI (Class 10)", "status": "Available", "issued_to": "-", "shelf": "Shelf A-2"},
            {"id": "B004", "title": "Artificial Intelligence for Class 10", "author": "Sumita Arora", "type": "AI (Class 10)", "status": "Issued", "issued_to": "Riya Das", "shelf": "Due: Jan 15"},
            # Class 11
            {"id": "B005", "title": "Computer Science with Python - Class 11 (Code 083)", "author": "Sumita Arora", "type": "CS (Class 11)", "status": "Available", "issued_to": "-", "shelf": "Shelf B-1"},
            {"id": "B006", "title": "Computer Science - Class 11 (Textbook)", "author": "NCERT", "type": "CS (Class 11)", "status": "Available", "issued_to": "-", "shelf": "Shelf B-1"},
            {"id": "B007", "title": "Artificial Intelligence - Class 11 (Code 843)", "author": "CBSE / Preeti Arora", "type": "AI (Class 11)", "status": "Issued", "issued_to": "Dhiya Kalita", "shelf": "Due: Jan 22"},
            # Class 12
            {"id": "B008", "title": "Computer Science with Python - Class 12 (Code 083)", "author": "Sumita Arora", "type": "CS (Class 12)", "status": "Available", "issued_to": "-", "shelf": "Shelf B-2"},
            {"id": "B009", "title": "Computer Science - Class 12 (Textbook)", "author": "NCERT", "type": "CS (Class 12)", "status": "Available", "issued_to": "-", "shelf": "Shelf B-2"},
            {"id": "B010", "title": "Artificial Intelligence - Class 12 (Code 843)", "author": "CBSE / Preeti Arora", "type": "AI (Class 12)", "status": "Available", "issued_to": "-", "shelf": "Shelf B-3"},
        ]

        self.build_topbar()
        self.build_sidebar()
        self.build_main_content()
        self.refresh_table()
        self.update_stats()

    # 1. Top Header Bar
    def build_topbar(self):
        topbar = tk.Frame(self.root, bg="#312E81", height=64)
        topbar.pack(side="top", fill="x")
        topbar.pack_propagate(False)

        # Logo & Title
        tk.Label(
            topbar,
            text="📚 LIBRARY MANAGEMENT SYSTEM",
            font=("Segoe UI", 15, "bold"),
            bg="#312E81",
            fg="#38BDF8"
        ).pack(side="left", padx=20)

        # Administrator Badge (Right)
        admin_frame = tk.Frame(topbar, bg="#312E81")
        admin_frame.pack(side="right", padx=20)
        tk.Label(admin_frame, text="👤 Daiji Kalita", font=("Segoe UI", 10, "bold"), bg="#312E81", fg="white").pack(anchor="e")
        tk.Label(admin_frame, text="Administrator | CS & AI Dept.", font=("Segoe UI", 8), bg="#312E81", fg="#C7D2FE").pack(anchor="e")

        # Search Bar (Center-Right)
        search_frame = tk.Frame(topbar, bg="#4338CA", padx=10, pady=5)
        search_frame.pack(side="right", padx=30)
        tk.Label(search_frame, text="🔍", bg="#4338CA", fg="white", font=("Segoe UI", 10)).pack(side="left")
        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *args: self.refresh_table())
        search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Segoe UI", 10),
            bg="#4338CA",
            fg="white",
            insertbackground="white",
            relief="flat",
            width=32
        )
        search_entry.pack(side="left", padx=5)

    # 2. Left Colorful Sidebar
    def build_sidebar(self):
        sidebar = tk.Frame(self.root, bg="#1E1B4B", width=230)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Frame(sidebar, bg="#1E1B4B", height=15).pack()

        menu_items = [
            ("🏠  Dashboard", "#06B6D4", self.refresh_table),
            ("📚  Book Inventory", "#F59E0B", self.refresh_table),
            ("🔄  Issue / Return", "#EF4444", self.open_issue_dialog),
            ("👥  Students & Members", "#10B981", lambda: messagebox.showinfo("Members", "Total Registered Students: 320")),
            ("➕  Add New Book", "#8B5CF6", self.open_add_dialog),
            ("📊  Library Reports", "#F97316", lambda: messagebox.showinfo("Reports", "All reports are up to date!")),
            ("⚙  Settings", "#3B82F6", lambda: messagebox.showinfo("Settings", "Using In-Memory Python Data Store\nAdmin: Daiji Kalita")),
        ]

        for text, color, cmd in menu_items:
            btn = tk.Button(
                sidebar,
                text=text,
                font=("Segoe UI", 10, "bold"),
                bg="#1E1B4B" if "Dashboard" not in text else color,
                fg="white",
                activebackground=color,
                activeforeground="white",
                anchor="w",
                padx=20,
                pady=11,
                relief="flat",
                cursor="hand2",
                command=cmd
            )
            btn.pack(fill="x", padx=12, pady=4)

        # Bottom Status Badge
        footer = tk.Frame(sidebar, bg="#312E81", padx=12, pady=10)
        footer.pack(side="bottom", fill="x", padx=12, pady=15)
        tk.Label(footer, text="Powered by Python", font=("Segoe UI", 9, "bold"), bg="#312E81", fg="#FACC15").pack(anchor="w")
        tk.Label(footer, text="● Online & Connected", font=("Segoe UI", 8), bg="#312E81", fg="#000000").pack(anchor="w")

    # 3. Main Content Area
    def build_main_content(self):
        self.main = tk.Frame(self.root, bg="#F1F5F9")
        self.main.pack(side="right", fill="both", expand=True, padx=20, pady=15)

        tk.Label(self.main, text="Dashboard", font=("Segoe UI", 18, "bold"), bg="#F1F5F9", fg="#0F172A").pack(anchor="w", pady=(0, 10))

        # Top 4 Colorful Stat Cards
        cards_frame = tk.Frame(self.main, bg="#F1F5F9")
        cards_frame.pack(fill="x", pady=(0, 15))
        for i in range(4):
            cards_frame.columnconfigure(i, weight=1)

        self.card_total = self.create_stat_card(cards_frame, 0, "Total Books", "0", "In Library", "#0EA5E9", "📘")
        self.card_avail = self.create_stat_card(cards_frame, 1, "Available", "0", "In Stock", "#10B981", "✅")
        self.card_issued = self.create_stat_card(cards_frame, 2, "Issued", "0", "On Loan", "#F59E0B", "📤")
        self.card_overdue = self.create_stat_card(cards_frame, 3, "Overdue", "0", "Requires Return", "#EC4899", "🔔")

        # Lower Split Grid (Left: Table, Right: Chart + Quick Actions)
        lower_frame = tk.Frame(self.main, bg="#F1F5F9")
        lower_frame.pack(fill="both", expand=True)

        # Left Panel: Book Catalog Table
        table_card = tk.Frame(lower_frame, bg="white", padx=15, pady=12, highlightbackground="#E2E8F0", highlightthickness=1)
        table_card.pack(side="left", fill="both", expand=True, padx=(0, 12))

        tk.Label(table_card, text="CBSE AI & CS Book Catalog (Classes 9–12)", font=("Segoe UI", 12, "bold"), bg="white", fg="#1E293B").pack(anchor="w", pady=(0, 10))

        # Styling Treeview
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", font=("Segoe UI", 9), rowheight=32, background="white", fieldbackground="white", borderwidth=0)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#EEF2FF", foreground="#312E81", borderwidth=0)
        style.map("Treeview", background=[("selected", "#DBEAFE")], foreground=[("selected", "#1E3A8A")])

        cols = ("ID", "Title", "Author", "Category", "Status", "Shelf/Due")
        self.tree = ttk.Treeview(table_card, columns=cols, show="headings", selectmode="browse")
        widths = [50, 275, 130, 100, 135, 90]
        for col, w in zip(cols, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="w" if col in ("Title", "Author") else "center")

        self.tree.tag_configure("available", background="#F0FDF4", foreground="#000000")
        self.tree.tag_configure("issued", background="#FFFBEB", foreground="#92400E")
        self.tree.pack(fill="both", expand=True)

        # Right Panel: Chart + Quick Actions
        right_panel = tk.Frame(lower_frame, bg="#F1F5F9", width=270)
        right_panel.pack(side="right", fill="y")
        right_panel.pack_propagate(False)

        # Weekly Circulation Bar Chart
        chart_card = tk.Frame(right_panel, bg="white", padx=12, pady=10, highlightbackground="#E2E8F0", highlightthickness=1)
        chart_card.pack(fill="x", pady=(0, 12))
        tk.Label(chart_card, text="Weekly Book Circulation", font=("Segoe UI", 11, "bold"), bg="white", fg="#1E293B").pack(anchor="w")

        canvas = tk.Canvas(chart_card, bg="white", height=130, highlightthickness=0)
        canvas.pack(fill="x", pady=5)
        days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
        values = [55, 95, 70, 45, 80]
        colors = ["#38BDF8", "#8B5CF6", "#F59E0B", "#10B981", "#F43F5E"]
        for i, (day, val, col) in enumerate(zip(days, values, colors)):
            x0 = 18 + i * 46
            y0 = 105 - val
            x1 = x0 + 28
            y1 = 105
            canvas.create_rectangle(x0, y0, x1, y1, fill=col, outline="")
            canvas.create_text((x0 + x1) / 2, 118, text=day, font=("Segoe UI", 8, "bold"), fill="#475569")

        # Quick Actions Card
        actions_card = tk.Frame(right_panel, bg="white", padx=12, pady=12, highlightbackground="#E2E8F0", highlightthickness=1)
        actions_card.pack(fill="both", expand=True)
        tk.Label(actions_card, text="Quick Actions", font=("Segoe UI", 11, "bold"), bg="white", fg="#1E293B").pack(anchor="w", pady=(0, 10))

        action_btns = [
            ("⚡ Issue Book", "#10B981", self.open_issue_dialog),
            ("↩ Return Book", "#F43F5E", self.return_selected_book),
            ("➕ Add New Book", "#8B5CF6", self.open_add_dialog),
            ("🗑 Delete Selected", "#3B82F6", self.delete_selected_book),
        ]
        for label, col, cmd in action_btns:
            tk.Button(
                actions_card,
                text=label,
                font=("Segoe UI", 10, "bold"),
                bg=col,
                fg="white",
                activebackground="#1E293B",
                activeforeground="white",
                relief="flat",
                pady=8,
                cursor="hand2",
                command=cmd
            ).pack(fill="x", pady=5)

    def create_stat_card(self, parent, col, title, val, sub, color, icon):
        card = tk.Frame(parent, bg=color, padx=16, pady=14)
        card.grid(row=0, column=col, sticky="nsew", padx=(0 if col == 0 else 8, 0))

        top = tk.Frame(card, bg=color)
        top.pack(fill="x")
        tk.Label(top, text=title, font=("Segoe UI", 10, "bold"), bg=color, fg="white").pack(side="left")
        tk.Label(top, text=icon, font=("Segoe UI", 14), bg=color, fg="white").pack(side="right")

        val_lbl = tk.Label(card, text=val, font=("Segoe UI", 22, "bold"), bg=color, fg="white")
        val_lbl.pack(anchor="w", pady=(2, 0))
        tk.Label(card, text=sub, font=("Segoe UI", 8), bg=color, fg="#F8FAFC").pack(anchor="w")
        return val_lbl

    # --- Logic Methods ---
    def update_stats(self):
        total = len(self.books)
        avail = sum(1 for b in self.books if b["status"] == "Available")
        issued = total - avail
        self.card_total.config(text=str(total))
        self.card_avail.config(text=str(avail))
        self.card_issued.config(text=str(issued))

    def refresh_table(self):
        query = self.search_var.get().strip().lower()
        for row in self.tree.get_children():
            self.tree.delete(row)

        for b in self.books:
            if query in b["title"].lower() or query in b["author"].lower() or query in b["type"].lower():
                status_text = "Available" if b["status"] == "Available" else f"Issued: {b['issued_to']}"
                tag = "available" if b["status"] == "Available" else "issued"
                self.tree.insert("", "end", values=(b["id"], b["title"], b["author"], b["type"], status_text, b["shelf"]), tags=(tag,))

    def open_add_dialog(self):
        win = tk.Toplevel(self.root)
        win.title("Add New Book")
        win.geometry("340x290")
        win.configure(bg="white")
        win.grab_set()

        fields = {}
        for label in ["Title", "Author", "Category", "Shelf"]:
            tk.Label(win, text=label + ":", font=("Segoe UI", 9, "bold"), bg="white").pack(anchor="w", padx=20, pady=(10, 0))
            ent = tk.Entry(win, font=("Segoe UI", 10), bg="#F8FAFC", relief="solid", bd=1)
            ent.pack(fill="x", padx=20, pady=2)
            fields[label] = ent

        def save():
            title = fields["Title"].get().strip()
            author = fields["Author"].get().strip()
            if not title or not author:
                messagebox.showwarning("Missing Information", "Please enter both the Book Title and Author Name.")
                return
            new_id = f"B{len(self.books)+1:03d}"
            self.books.append({
                "id": new_id,
                "title": title,
                "author": author,
                "type": fields["Category"].get().strip() or "General",
                "status": "Available",
                "issued_to": "-",
                "shelf": fields["Shelf"].get().strip() or "Shelf A-2"
            })
            self.refresh_table()
            self.update_stats()
            win.destroy()

        tk.Button(win, text="Save Book", bg="#8B5CF6", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", pady=6, command=save).pack(fill="x", padx=20, pady=15)

    def open_issue_dialog(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Select Book", "Please select a book from the table first.")
            return
        book_id = self.tree.item(selected[0])["values"][0]
        book = next((b for b in self.books if b["id"] == book_id), None)
        if not book or book["status"] != "Available":
            messagebox.showwarning("Unavailable", "This book is already issued to a student.")
            return

        win = tk.Toplevel(self.root)
        win.title("Issue Book")
        win.geometry("320x180")
        win.configure(bg="white")
        win.grab_set()

        tk.Label(win, text=f"Issuing: {book['title']}", font=("Segoe UI", 9, "bold"), bg="white", fg="#312E81").pack(pady=(15, 5))
        tk.Label(win, text="Student Name:", font=("Segoe UI", 9), bg="white").pack(anchor="w", padx=20)
        student_ent = tk.Entry(win, font=("Segoe UI", 10), bg="#F8FAFC", relief="solid", bd=1)
        student_ent.pack(fill="x", padx=20, pady=5)

        def confirm():
            student = student_ent.get().strip()
            if not student:
                messagebox.showwarning("Missing Name", "Please enter the student's name.")
                return
            book["status"] = "Issued"
            book["issued_to"] = student
            book["shelf"] = "Due: 14 Days"
            self.refresh_table()
            self.update_stats()
            win.destroy()

        tk.Button(win, text="Confirm Issue", bg="#10B981", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", pady=6, command=confirm).pack(fill="x", padx=20, pady=12)

    def return_selected_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Select Book", "Please select a book from the table to return.")
            return
        book_id = self.tree.item(selected[0])["values"][0]
        book = next((b for b in self.books if b["id"] == book_id), None)
        if book and book["status"] == "Issued":
            book["status"] = "Available"
            book["issued_to"] = "-"
            book["shelf"] = "Shelf A-1"
            self.refresh_table()
            self.update_stats()
            messagebox.showinfo("Book Returned", f"'{book['title']}' has been successfully returned.")
        else:
            messagebox.showinfo("Already Available", "This book is currently in stock and not issued.")

    def delete_selected_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Select Book", "Please select a book to delete.")
            return
        book_id = self.tree.item(selected[0])["values"][0]
        self.books = [b for b in self.books if b["id"] != book_id]
        self.refresh_table()
        self.update_stats()

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryDashboard(root)
    root.mainloop()