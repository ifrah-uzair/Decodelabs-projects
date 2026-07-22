"""
gui.py
-------
Graphical User Interface for the Smart AI Course Recommendation System.

This module connects the Tkinter-based GUI with the existing backend
(CourseDataset and RecommendationEngine). No backend logic is modified here.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from src.dataset import CourseDataset
from src.recommender import RecommendationEngine


class RecommendationGUI:
    """Main GUI class for the Smart AI Course Recommendation System."""

    def __init__(self):
        """Initialize the main window, load data, and build the interface."""

        # ---------------- Main Window Setup ----------------
        self.root = tk.Tk()
        self.root.title("Smart AI Course Recommendation System")

        # ---------------- Center Window on Screen ----------------
        window_width = 850
        window_height = 650

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        x_position = (screen_width // 2) - (window_width // 2)
        y_position = (screen_height // 2) - (window_height // 2)

        self.root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
        self.root.resizable(False, False)
        self.root.configure(bg="#F4F6F9")

        # ---------------- Load Dataset & Backend ----------------
        self.dataset_loader = CourseDataset("data/courses.csv")
        self.courses_data = self.dataset_loader.load_data()

        if self.courses_data is None:
            messagebox.showerror(
                "Dataset Error",
                "Could not load the course dataset.\n"
                "Please make sure 'data/courses.csv' exists."
            )
            self.root.destroy()
            return

        self.engine = RecommendationEngine(self.courses_data)

        # ---------------- Combobox Options ----------------
        self.category_options = [
            "Programming",
            "Web Development",
            "AI",
            "Database",
            "Data Science"
        ]
        self.level_options = ["Beginner", "Intermediate", "Advanced"]
        self.duration_options = ["Short", "Medium", "Long"]
        self.price_options = ["Free", "Paid"]

        # Build all widgets
        self.create_widgets()

        # ---------------- Enter Key Binding ----------------
        self.root.bind("<Return>", lambda event: self.recommend_courses())

        # ---------------- Set Initial Focus ----------------
        self.category_combo.focus_set()

    def create_widgets(self):
        """Create and place all widgets on the main window."""

        # ---------------- Heading ----------------
        heading_label = tk.Label(
            self.root,
            text="Smart AI Course Recommendation System",
            font=("Segoe UI", 20, "bold"),
            bg="#F4F6F9",
            fg="#1F2937"
        )
        heading_label.pack(pady=20)

        # ---------------- User Preferences Frame ----------------
        preferences_frame = tk.LabelFrame(
            self.root,
            text="User Preferences",
            font=("Segoe UI", 12, "bold"),
            bg="#F4F6F9",
            fg="#1F2937",
            padx=20,
            pady=15
        )
        preferences_frame.pack(padx=30, pady=10, fill="x")

        # Configure grid columns for even spacing
        preferences_frame.columnconfigure(0, weight=1)
        preferences_frame.columnconfigure(1, weight=1)
        preferences_frame.columnconfigure(2, weight=1)
        preferences_frame.columnconfigure(3, weight=1)

        label_font = ("Segoe UI", 10, "bold")

        # ----- Category -----
        tk.Label(
            preferences_frame, text="Category",
            font=label_font, bg="#F4F6F9"
        ).grid(row=0, column=0, padx=10, pady=(0, 5), sticky="w")

        self.category_combo = ttk.Combobox(
            preferences_frame,
            values=self.category_options,
            state="readonly",
            width=18
        )
        self.category_combo.grid(row=1, column=0, padx=10, pady=(0, 10))

        # ----- Level -----
        tk.Label(
            preferences_frame, text="Level",
            font=label_font, bg="#F4F6F9"
        ).grid(row=0, column=1, padx=10, pady=(0, 5), sticky="w")

        self.level_combo = ttk.Combobox(
            preferences_frame,
            values=self.level_options,
            state="readonly",
            width=18
        )
        self.level_combo.grid(row=1, column=1, padx=10, pady=(0, 10))

        # ----- Duration -----
        tk.Label(
            preferences_frame, text="Duration",
            font=label_font, bg="#F4F6F9"
        ).grid(row=0, column=2, padx=10, pady=(0, 5), sticky="w")

        self.duration_combo = ttk.Combobox(
            preferences_frame,
            values=self.duration_options,
            state="readonly",
            width=18
        )
        self.duration_combo.grid(row=1, column=2, padx=10, pady=(0, 10))

        # ----- Price -----
        tk.Label(
            preferences_frame, text="Price",
            font=label_font, bg="#F4F6F9"
        ).grid(row=0, column=3, padx=10, pady=(0, 5), sticky="w")

        self.price_combo = ttk.Combobox(
            preferences_frame,
            values=self.price_options,
            state="readonly",
            width=18
        )
        self.price_combo.grid(row=1, column=3, padx=10, pady=(0, 10))

        # ---------------- Buttons Frame ----------------
        buttons_frame = tk.Frame(self.root, bg="#F4F6F9")
        buttons_frame.pack(pady=15)

        button_font = ("Segoe UI", 10, "bold")

        recommend_btn = tk.Button(
            buttons_frame,
            text="Recommend",
            font=button_font,
            bg="#2563EB",
            fg="white",
            width=15,
            command=self.recommend_courses
        )
        recommend_btn.grid(row=0, column=0, padx=10)

        clear_btn = tk.Button(
            buttons_frame,
            text="Clear",
            font=button_font,
            bg="#6B7280",
            fg="white",
            width=15,
            command=self.clear_fields
        )
        clear_btn.grid(row=0, column=1, padx=10)

        exit_btn = tk.Button(
            buttons_frame,
            text="Exit",
            font=button_font,
            bg="#DC2626",
            fg="white",
            width=15,
            command=self.root.destroy
        )
        exit_btn.grid(row=0, column=2, padx=10)

        # ---------------- Results Treeview ----------------
        results_frame = tk.LabelFrame(
            self.root,
            text="Recommended Courses",
            font=("Segoe UI", 12, "bold"),
            bg="#F4F6F9",
            fg="#1F2937",
            padx=10,
            pady=10
        )
        results_frame.pack(padx=30, pady=10, fill="both", expand=True)

        columns = ("Course", "Category", "Level", "Rating", "Price", "Score")

        self.tree = ttk.Treeview(
            results_frame,
            columns=columns,
            show="headings",
            height=10
        )

        # Column headings and widths
        self.tree.heading("Course", text="Course")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Level", text="Level")
        self.tree.heading("Rating", text="Rating")
        self.tree.heading("Price", text="Price")
        self.tree.heading("Score", text="Score")

        self.tree.column("Course", width=230, anchor="w")
        self.tree.column("Category", width=130, anchor="center")
        self.tree.column("Level", width=110, anchor="center")
        self.tree.column("Rating", width=90, anchor="center")
        self.tree.column("Price", width=90, anchor="center")
        self.tree.column("Score", width=90, anchor="center")

        # Scrollbar for the Treeview
        scrollbar = ttk.Scrollbar(
            results_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def recommend_courses(self):
        """Validate input fields, call the recommendation engine,
        and display results in the Treeview."""

        category = self.category_combo.get()
        level = self.level_combo.get()
        duration = self.duration_combo.get()
        price = self.price_combo.get()

        # ---------------- Validation ----------------
        if not category or not level or not duration or not price:
            messagebox.showwarning(
                "Missing Information",
                "Please select all preferences before proceeding."
            )
            return

        # ---------------- Build User Preferences ----------------
        user_preferences = {
            "Category": category,
            "Level": level,
            "Duration": duration,
            "Language": "English",
            "Price": price,
            "Rating": 4.5
        }

        # ---------------- Get Recommendations ----------------
        recommendations = self.engine.recommend_courses(user_preferences)

        # Clear old rows before inserting new ones
        for row in self.tree.get_children():
            self.tree.delete(row)

        if not recommendations:
            messagebox.showinfo(
                "No Results",
                "No matching courses were found."
            )
            return

        # ---------------- Insert New Rows ----------------
        for course in recommendations:
            score_display = f"{course['Score']}%"

            self.tree.insert(
                "",
                "end",
                values=(
                    course["Course"],
                    course["Category"],
                    course["Level"],
                    course["Rating"],
                    course["Price"],
                    score_display
                )
            )

        # ---------------- Update Window Title ----------------
        self.root.title(
            f"Smart AI Course Recommendation System - "
            f"{len(recommendations)} Recommendations Found"
        )

    def clear_fields(self):
        """Clear all Comboboxes and remove all rows from the Treeview."""

        self.category_combo.set("")
        self.level_combo.set("")
        self.duration_combo.set("")
        self.price_combo.set("")

        for row in self.tree.get_children():
            self.tree.delete(row)

        # ---------------- Reset Window Title ----------------
        self.root.title("Smart AI Course Recommendation System")

        # ---------------- Reset Focus ----------------
        self.category_combo.focus_set()

    def run(self):
        """Start the Tkinter main event loop."""
        self.root.mainloop()


if __name__ == "__main__":
    app = RecommendationGUI()
    app.run()