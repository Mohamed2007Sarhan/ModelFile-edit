import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext, simpledialog
import subprocess
import json
import os
import threading
from datetime import datetime
import re

class AdvancedOllamaEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("NeuralForge - Ollama Model Editor")
        self.root.geometry("1400x900")
        self.root.configure(bg="#0D0D0D")
        
        # Make window resizable with minimum size
        self.root.minsize(1000, 700)
        
        # Custom colors for modern dark theme
        self.colors = {
            "bg_primary": "#0D0D0D",
            "bg_secondary": "#1A1A1A",
            "bg_tertiary": "#2A2A2A",
            "accent_primary": "#BB86FC",
            "accent_secondary": "#03DAC6",
            "accent_tertiary": "#CF6679",
            "text_primary": "#FFFFFF",
            "text_secondary": "#E0E0E0",
            "text_tertiary": "#B0B0B0",
            "success": "#4CAF50",
            "warning": "#FFC107",
            "error": "#F44336"
        }
        
        # Configure modern styles
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.configure_styles()
        
        # Model information
        self.current_model = "gpt-oss:20b"
        self.models_list = []
        self.model_content = ""
        self.modified_content = ""
        
        # Status variable
        self.status_var = tk.StringVar(value="Ready")
        
        # Animation variables
        self.animation_id = None
        self.pulse_colors = ["#BB86FC", "#03DAC6", "#3700B3", "#03DAC6", "#BB86FC"]
        self.pulse_index = 0
        
        self.create_widgets()
        self.load_model_info()
        self.load_models_list()
        
        # Start status bar animation
        self.animate_status()
        
    def configure_styles(self):
        # Configure modern button style
        self.style.configure("Modern.TButton", 
                           background=self.colors["accent_primary"],
                           foreground=self.colors["text_primary"],
                           borderwidth=0,
                           focusthickness=0,
                           focuscolor="none",
                           padding=12,
                           relief="flat",
                           font=("Segoe UI", 11, "bold"))
        self.style.map("Modern.TButton",
                      background=[('active', self.colors["accent_secondary"]), 
                                ('pressed', self.colors["accent_tertiary"])],
                      foreground=[('active', '#FFFFFF'), ('pressed', '#FFFFFF')])
        
        # Configure outline button style
        self.style.configure("Outline.TButton",
                           background=self.colors["bg_primary"],
                           foreground=self.colors["accent_primary"],
                           borderwidth=2,
                           bordercolor=self.colors["accent_primary"],
                           focusthickness=0,
                           focuscolor="none",
                           padding=12,
                           relief="flat",
                           font=("Segoe UI", 11, "bold"))
        self.style.map("Outline.TButton",
                      background=[('active', self.colors["accent_primary"]), 
                                ('pressed', self.colors["accent_tertiary"])],
                      foreground=[('active', '#FFFFFF'), ('pressed', '#FFFFFF')])
        
        # Configure label style
        self.style.configure("TLabel",
                           background=self.colors["bg_primary"],
                           foreground=self.colors["text_primary"],
                           font=("Segoe UI", 11))
        
        # Configure title label style
        self.style.configure("Title.TLabel",
                           background=self.colors["bg_primary"],
                           foreground=self.colors["accent_primary"],
                           font=("Segoe UI", 36, "bold"))
        
        # Configure subtitle label style
        self.style.configure("Subtitle.TLabel",
                           background=self.colors["bg_primary"],
                           foreground=self.colors["accent_secondary"],
                           font=("Segoe UI", 16, "bold"))
        
        # Configure frame style
        self.style.configure("TFrame",
                           background=self.colors["bg_primary"])
        
        # Configure card frame style
        self.style.configure("Card.TFrame",
                           background=self.colors["bg_secondary"],
                           relief="flat")
        
        # Configure labelframe style with modern styling
        self.style.configure("Modern.TLabelframe",
                           background=self.colors["bg_secondary"],
                           foreground=self.colors["text_primary"],
                           borderwidth=0,
                           relief="flat")
        self.style.configure("Modern.TLabelframe.Label",
                           background=self.colors["bg_secondary"],
                           foreground=self.colors["accent_primary"],
                           font=("Segoe UI", 14, "bold"))
        
        # Configure entry style
        self.style.configure("Modern.TEntry",
                           fieldbackground=self.colors["bg_tertiary"],
                           foreground=self.colors["text_primary"],
                           insertcolor=self.colors["text_primary"],
                           borderwidth=0,
                           relief="flat")
        
        # Configure combobox style
        self.style.configure("Modern.TCombobox",
                           fieldbackground=self.colors["bg_tertiary"],
                           background=self.colors["bg_tertiary"],
                           foreground=self.colors["text_primary"],
                           borderwidth=0,
                           relief="flat")
        
        # Configure notebook style
        self.style.configure("Modern.TNotebook",
                           background=self.colors["bg_primary"],
                           borderwidth=0)
        self.style.configure("Modern.TNotebook.Tab",
                           background=self.colors["bg_secondary"],
                           foreground=self.colors["text_secondary"],
                           padding=[25, 10],
                           font=("Segoe UI", 12, "bold"))
        self.style.map("Modern.TNotebook.Tab",
                      background=[('selected', self.colors["accent_primary"])],
                      foreground=[('selected', '#000000')],
                      expand=[('selected', [1, 1, 1, 0])])
        
        # Configure scrollbar style
        self.style.configure("Modern.Vertical.TScrollbar",
                           background=self.colors["accent_primary"],
                           troughcolor=self.colors["bg_tertiary"],
                           arrowsize=18,
                           relief="flat")
        
        # Configure treeview style
        self.style.configure("Modern.Treeview",
                           background=self.colors["bg_tertiary"],
                           foreground=self.colors["text_primary"],
                           fieldbackground=self.colors["bg_tertiary"],
                           borderwidth=0,
                           relief="flat")
        self.style.configure("Modern.Treeview.Heading",
                           background=self.colors["accent_primary"],
                           foreground=self.colors["text_primary"],
                           relief="flat",
                           font=("Segoe UI", 11, "bold"))
        self.style.map("Modern.Treeview.Heading",
                      background=[('active', self.colors["accent_secondary"])])
        
        # Configure status bar style
        self.style.configure("Status.TLabel",
                           background=self.colors["bg_secondary"],
                           foreground=self.colors["text_secondary"],
                           font=("Segoe UI", 11),
                           borderwidth=0,
                           relief="flat")
        
    def create_widgets(self):
        # Create main container with gradient effect
        self.main_container = tk.Frame(self.root, bg=self.colors["bg_primary"])
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Header with animated title
        header_frame = ttk.Frame(self.main_container)
        header_frame.pack(fill=tk.X, padx=30, pady=(30, 20))
        
        # Animated title
        title_frame = ttk.Frame(header_frame)
        title_frame.pack(fill=tk.X)
        
        title_label = ttk.Label(title_frame, text="NEURALFORGE", 
                               style="Title.TLabel")
        title_label.pack(side=tk.LEFT)
        
        subtitle_label = ttk.Label(title_frame, text="Advanced Ollama Model Editor", 
                                  style="Subtitle.TLabel")
        subtitle_label.pack(side=tk.LEFT, padx=(15, 0))
        
        # Decorative line
        line_frame = tk.Frame(self.main_container, height=3, bg=self.colors["accent_primary"])
        line_frame.pack(fill=tk.X, padx=30, pady=(0, 30))
        
        # Status bar
        self.status_bar = ttk.Label(self.main_container, textvariable=self.status_var,
                              style="Status.TLabel")
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X, padx=30, pady=(20, 30))
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(self.main_container, style="Modern.TNotebook")
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=30, pady=(0, 20))
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_model_tab()
        self.create_editor_tab()
        self.create_advanced_editor_tab()
        self.create_chat_tab()
        
    def create_dashboard_tab(self):
        dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(dashboard_frame, text="Dashboard")
        
        # Dashboard title
        dash_title = ttk.Label(dashboard_frame, text="System Overview", 
                              font=("Segoe UI", 24, "bold"))
        dash_title.pack(pady=(20, 30))
        
        # Stats cards
        stats_frame = ttk.Frame(dashboard_frame)
        stats_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Models card
        models_card = ttk.Frame(stats_frame, style="Card.TFrame")
        models_card.pack(side=tk.LEFT, padx=(0, 20), fill=tk.BOTH, expand=True)
        
        models_header = tk.Frame(models_card, bg=self.colors["accent_primary"], height=5)
        models_header.pack(fill=tk.X)
        models_header.pack_propagate(False)
        
        models_content = ttk.Frame(models_card)
        models_content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.models_count_var = tk.StringVar(value="0")
        models_count_label = ttk.Label(models_content, textvariable=self.models_count_var,
                                      font=("Segoe UI", 40, "bold"),
                                      foreground=self.colors["accent_primary"])
        models_count_label.pack(pady=(0, 10))
        
        ttk.Label(models_content, text="Installed Models", 
                 font=("Segoe UI", 14)).pack()
        
        # System info card
        sys_card = ttk.Frame(stats_frame, style="Card.TFrame")
        sys_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        sys_header = tk.Frame(sys_card, bg=self.colors["accent_secondary"], height=5)
        sys_header.pack(fill=tk.X)
        sys_header.pack_propagate(False)
        
        sys_content = ttk.Frame(sys_card)
        sys_content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        ttk.Label(sys_content, text="System Status", 
                 font=("Segoe UI", 16, "bold"),
                 foreground=self.colors["accent_secondary"]).pack(pady=(0, 15))
        
        sys_info = ttk.Label(sys_content, text="Ollama Service: Running\nPython Version: 3.x\nInterface: Modern Dark Theme",
                            justify=tk.LEFT,
                            font=("Segoe UI", 12))
        sys_info.pack()
        
        # Quick actions
        actions_frame = ttk.LabelFrame(dashboard_frame, text="Quick Actions", style="Modern.TLabelframe")
        actions_frame.pack(fill=tk.X, pady=(0, 30))
        
        btn_frame = ttk.Frame(actions_frame)
        btn_frame.pack(pady=25)
        
        ttk.Button(btn_frame, text="Refresh Models", 
                  style="Modern.TButton",
                  command=self.load_models_list).pack(side=tk.LEFT, padx=(0, 20))
        ttk.Button(btn_frame, text="Load Model", 
                  style="Modern.TButton",
                  command=self.load_model_info).pack(side=tk.LEFT, padx=(0, 20))
        ttk.Button(btn_frame, text="Create New Model", 
                  style="Modern.TButton",
                  command=self.export_new_model).pack(side=tk.LEFT, padx=(0, 20))
        
        # Recent activity
        activity_frame = ttk.LabelFrame(dashboard_frame, text="Recent Activity", style="Modern.TLabelframe")
        activity_frame.pack(fill=tk.BOTH, expand=True)
        
        self.activity_text = scrolledtext.ScrolledText(activity_frame, wrap=tk.WORD,
                                                      height=12,
                                                      bg=self.colors["bg_tertiary"], 
                                                      fg=self.colors["text_primary"],
                                                      insertbackground=self.colors["text_primary"],
                                                      font=("Segoe UI", 11),
                                                      borderwidth=0,
                                                      relief="flat")
        self.activity_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Add sample activity
        self.log_activity("Application started")
        self.log_activity("Loaded model: gpt-oss:20b")
        
    def create_model_tab(self):
        model_frame = ttk.Frame(self.notebook)
        self.notebook.add(model_frame, text="Model Info")
        
        # Model selection
        model_select_frame = ttk.Frame(model_frame)
        model_select_frame.pack(fill=tk.X, pady=(20, 30))
        
        ttk.Label(model_select_frame, text="Select Model:", 
                 font=("Segoe UI", 14, "bold")).pack(side=tk.LEFT)
        
        self.model_var = tk.StringVar(value=self.current_model)
        self.model_combo = ttk.Combobox(model_select_frame, textvariable=self.model_var, 
                                  values=self.models_list, width=40,
                                  font=("Segoe UI", 12),
                                  style="Modern.TCombobox")
        self.model_combo.pack(side=tk.LEFT, padx=(20, 0))
        
        ttk.Button(model_select_frame, text="Refresh", 
                  style="Outline.TButton",
                  command=self.load_models_list).pack(side=tk.LEFT, padx=(20, 0))
        
        ttk.Button(model_select_frame, text="Load Model", 
                  style="Outline.TButton",
                  command=self.load_model_info).pack(side=tk.LEFT, padx=(20, 0))
        
        # Model details
        details_frame = ttk.Frame(model_frame)
        details_frame.pack(fill=tk.X, pady=(0, 30))
        
        ttk.Label(details_frame, text="Model Details:", 
                 font=("Segoe UI", 20, "bold")).pack(anchor=tk.W)
        
        # Info grid
        info_grid = ttk.Frame(details_frame)
        info_grid.pack(fill=tk.X, pady=(20, 0))
        
        # Model name
        ttk.Label(info_grid, text="Name:", 
                 font=("Segoe UI", 12)).grid(row=0, column=0, sticky=tk.W, padx=(0, 20))
        self.model_name_var = tk.StringVar()
        ttk.Label(info_grid, textvariable=self.model_name_var, 
                 font=("Segoe UI", 12, "bold"),
                 foreground=self.colors["accent_primary"]).grid(row=0, column=1, sticky=tk.W)
        
        # Model size
        ttk.Label(info_grid, text="Size:", 
                 font=("Segoe UI", 12)).grid(row=0, column=2, sticky=tk.W, padx=(40, 20))
        self.model_size_var = tk.StringVar()
        ttk.Label(info_grid, textvariable=self.model_size_var, 
                 font=("Segoe UI", 12, "bold"),
                 foreground=self.colors["accent_primary"]).grid(row=0, column=3, sticky=tk.W)
        
        # Last modified
        ttk.Label(info_grid, text="Modified:", 
                 font=("Segoe UI", 12)).grid(row=1, column=0, sticky=tk.W, padx=(0, 20), pady=(20, 0))
        self.model_modified_var = tk.StringVar()
        ttk.Label(info_grid, textvariable=self.model_modified_var, 
                 font=("Segoe UI", 12, "bold"),
                 foreground=self.colors["accent_primary"]).grid(row=1, column=1, sticky=tk.W, pady=(20, 0))
        
        # Model info display
        info_frame = ttk.LabelFrame(model_frame, text="Model Information", style="Modern.TLabelframe")
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        self.info_text = scrolledtext.ScrolledText(info_frame, wrap=tk.WORD,
                                                  bg=self.colors["bg_tertiary"], 
                                                  fg=self.colors["text_primary"],
                                                  insertbackground=self.colors["text_primary"],
                                                  font=("Consolas", 12),
                                                  borderwidth=0,
                                                  relief="flat")
        self.info_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
    def create_editor_tab(self):
        editor_frame = ttk.Frame(self.notebook)
        self.notebook.add(editor_frame, text="Model Editor")
        
        # Editor controls
        controls_frame = ttk.Frame(editor_frame)
        controls_frame.pack(fill=tk.X, pady=(20, 20))
        
        ttk.Label(controls_frame, text="Model File Editor:", 
                 font=("Segoe UI", 20, "bold")).pack(side=tk.LEFT)
        
        # Control buttons
        btn_frame = ttk.Frame(controls_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        ttk.Button(btn_frame, text="Export Backup", 
                  style="Outline.TButton",
                  command=self.export_backup).pack(side=tk.RIGHT, padx=(20, 0))
        
        ttk.Button(btn_frame, text="Save as New Model", 
                  style="Outline.TButton",
                  command=self.export_new_model).pack(side=tk.RIGHT, padx=(20, 0))
        
        ttk.Button(btn_frame, text="Save Changes", 
                  style="Modern.TButton",
                  command=self.save_changes).pack(side=tk.RIGHT, padx=(20, 0))
        
        ttk.Button(btn_frame, text="Validate", 
                  style="Outline.TButton",
                  command=self.validate_model).pack(side=tk.RIGHT, padx=(20, 0))
        
        # Text editor
        editor_container = ttk.Frame(editor_frame)
        editor_container.pack(fill=tk.BOTH, expand=True)
        
        self.editor_text = scrolledtext.ScrolledText(editor_container, wrap=tk.WORD,
                                                    bg=self.colors["bg_tertiary"], 
                                                    fg=self.colors["text_primary"],
                                                    insertbackground=self.colors["text_primary"],
                                                    font=("Consolas", 12),
                                                    borderwidth=0,
                                                    relief="flat")
        self.editor_text.pack(fill=tk.BOTH, expand=True)
        
        # Syntax highlighting tags
        self.editor_text.tag_configure("keyword", foreground=self.colors["accent_primary"], font=("Consolas", 12, "bold"))
        self.editor_text.tag_configure("string", foreground=self.colors["accent_secondary"])
        self.editor_text.tag_configure("comment", foreground="#666666", font=("Consolas", 12, "italic"))
        self.editor_text.tag_configure("section", foreground=self.colors["accent_tertiary"], font=("Consolas", 12, "bold"))
        
        # Bind text change event for syntax highlighting
        self.editor_text.bind("<KeyRelease>", self.highlight_syntax)
        
    def create_advanced_editor_tab(self):
        adv_editor_frame = ttk.Frame(self.notebook)
        self.notebook.add(adv_editor_frame, text="Advanced Editor")
        
        # Split frame for parameters and editor
        paned_window = ttk.PanedWindow(adv_editor_frame, orient=tk.HORIZONTAL)
        paned_window.pack(fill=tk.BOTH, expand=True)
        
        # Parameters panel
        params_frame = ttk.LabelFrame(paned_window, text="Model Parameters", style="Modern.TLabelframe")
        paned_window.add(params_frame, weight=1)
        
        # Parameters controls
        params_controls = ttk.Frame(params_frame)
        params_controls.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(params_controls, text="Quick Parameter Adjustments:", 
                 font=("Segoe UI", 16, "bold")).pack(side=tk.LEFT)
        
        ttk.Button(params_controls, text="Apply to Editor", 
                  style="Modern.TButton",
                  command=self.apply_parameters).pack(side=tk.RIGHT)
        
        # Parameters list
        params_list_frame = ttk.Frame(params_frame)
        params_list_frame.pack(fill=tk.BOTH, expand=True)
        
        self.params_tree = ttk.Treeview(params_list_frame, columns=("value"), show="tree headings", height=20, style="Modern.Treeview")
        self.params_tree.heading("#0", text="Parameter")
        self.params_tree.heading("value", text="Value")
        self.params_tree.column("#0", width=200)
        self.params_tree.column("value", width=250)
        
        # Add scrollbar
        params_scroll = ttk.Scrollbar(params_list_frame, orient=tk.VERTICAL, command=self.params_tree.yview, style="Modern.Vertical.TScrollbar")
        self.params_tree.configure(yscrollcommand=params_scroll.set)
        
        self.params_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        params_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Sample parameters
        self.params_tree.insert("", "end", "temperature", text="Temperature", values=["0.8"])
        self.params_tree.insert("", "end", "top_p", text="Top P", values=["0.9"])
        self.params_tree.insert("", "end", "repeat_penalty", text="Repeat Penalty", values=["1.1"])
        self.params_tree.insert("", "end", "seed", text="Seed", values=["42"])
        self.params_tree.insert("", "end", "num_ctx", text="Context Length", values=["2048"])
        self.params_tree.insert("", "end", "num_predict", text="Max Tokens", values=["512"])
        self.params_tree.insert("", "end", "stop", text="Stop Sequence", values=['"""'])
        
        # Editor panel
        editor_frame = ttk.LabelFrame(paned_window, text="Model Configuration", style="Modern.TLabelframe")
        paned_window.add(editor_frame, weight=2)
        
        # Editor controls
        adv_controls_frame = ttk.Frame(editor_frame)
        adv_controls_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(adv_controls_frame, text="Advanced Configuration:", 
                 font=("Segoe UI", 16, "bold")).pack(side=tk.LEFT)
        
        ttk.Button(adv_controls_frame, text="Generate Template", 
                  style="Modern.TButton",
                  command=self.generate_template).pack(side=tk.RIGHT, padx=(20, 0))
        
        # Text editor
        self.adv_editor_text = scrolledtext.ScrolledText(editor_frame, wrap=tk.WORD,
                                                        bg=self.colors["bg_tertiary"], 
                                                        fg=self.colors["text_primary"],
                                                        insertbackground=self.colors["text_primary"],
                                                        font=("Consolas", 12),
                                                        borderwidth=0,
                                                        relief="flat")
        self.adv_editor_text.pack(fill=tk.BOTH, expand=True)
        
    def create_chat_tab(self):
        chat_frame = ttk.Frame(self.notebook)
        self.notebook.add(chat_frame, text="Model Chat")
        
        # Chat controls
        chat_controls = ttk.Frame(chat_frame)
        chat_controls.pack(fill=tk.X, pady=(20, 20))
        
        ttk.Label(chat_controls, text="Test your model:", 
                 font=("Segoe UI", 20, "bold")).pack(side=tk.LEFT)
        
        self.test_model_var = tk.StringVar(value=self.current_model)
        self.test_model_combo = ttk.Combobox(chat_controls, textvariable=self.test_model_var, 
                                       values=self.models_list, width=40,
                                       font=("Segoe UI", 12),
                                       style="Modern.TCombobox")
        self.test_model_combo.pack(side=tk.LEFT, padx=(20, 0))
        
        ttk.Button(chat_controls, text="Refresh", 
                  style="Outline.TButton",
                  command=self.load_models_list).pack(side=tk.LEFT, padx=(20, 0))
        
        # Chat container with modern styling
        chat_container = ttk.Frame(chat_frame)
        chat_container.pack(fill=tk.BOTH, expand=True)
        
        # Chat display
        chat_display_frame = ttk.LabelFrame(chat_container, text="Chat History", style="Modern.TLabelframe")
        chat_display_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.chat_display = scrolledtext.ScrolledText(chat_display_frame, wrap=tk.WORD,
                                                     bg=self.colors["bg_tertiary"], 
                                                     fg=self.colors["text_primary"],
                                                     insertbackground=self.colors["text_primary"],
                                                     font=("Segoe UI", 12),
                                                     borderwidth=0,
                                                     relief="flat")
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Model info panel
        info_panel = ttk.LabelFrame(chat_container, text="Model Info", style="Modern.TLabelframe", width=300)
        info_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(20, 0))
        info_panel.pack_propagate(False)
        
        self.model_info_display = scrolledtext.ScrolledText(info_panel, wrap=tk.WORD,
                                                           bg=self.colors["bg_tertiary"], 
                                                           fg=self.colors["text_primary"],
                                                           insertbackground=self.colors["text_primary"],
                                                           font=("Segoe UI", 11),
                                                           borderwidth=0,
                                                           relief="flat")
        self.model_info_display.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # User input area with modern styling
        input_frame = ttk.Frame(chat_frame)
        input_frame.pack(fill=tk.X, pady=(20, 0))
        
        # Input label
        ttk.Label(input_frame, text="Your message:", 
                 font=("Segoe UI", 12, "bold")).pack(anchor=tk.W)
        
        # Text input
        self.user_input = scrolledtext.ScrolledText(input_frame, wrap=tk.WORD,
                                                   height=6,
                                                   bg=self.colors["bg_tertiary"], 
                                                   fg=self.colors["text_primary"],
                                                   insertbackground=self.colors["text_primary"],
                                                   font=("Segoe UI", 12),
                                                   borderwidth=0,
                                                   relief="flat")
        self.user_input.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        # Send button
        send_btn = ttk.Button(input_frame, text="Send Message", 
                             style="Modern.TButton",
                             command=self.send_message)
        send_btn.pack(side=tk.RIGHT, pady=(15, 0))
        
        # Bind Enter key to send message (but allow Shift+Enter for new line)
        self.user_input.bind("<Return>", self.on_enter_pressed)
        
        # Add welcome message with styling
        self.chat_display.insert(tk.END, "Welcome to NeuralForge Chat!\n", "welcome")
        self.chat_display.insert(tk.END, "Select a model and start chatting.\n\n", "info")
        self.chat_display.tag_configure("welcome", foreground=self.colors["accent_primary"], font=("Segoe UI", 12, "bold"))
        self.chat_display.tag_configure("info", foreground=self.colors["accent_secondary"])
        
    def load_models_list(self):
        try:
            result = subprocess.run(["ollama", "list"], capture_output=True, text=True, timeout=10, encoding='utf-8')
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')[1:]  # Skip header
                self.models_list = [line.split()[0] for line in lines if line.strip()]
                
                # Update combobox values
                self.model_combo['values'] = self.models_list
                self.test_model_combo['values'] = self.models_list
                
                # Update dashboard
                self.models_count_var.set(str(len(self.models_list)))
                
                self.log_activity(f"Refreshed models list ({len(self.models_list)} models found)")
                self.update_status("Models list refreshed", "success")
            else:
                self.update_status("Failed to refresh models", "error")
        except subprocess.TimeoutExpired:
            self.update_status("Timeout while refreshing models", "error")
        except Exception as e:
            self.update_status(f"Error refreshing models: {str(e)}", "error")
    
    def load_model_info(self):
        model_name = self.model_var.get()
        if not model_name:
            self.update_status("No model selected", "warning")
            return
            
        try:
            self.update_status(f"Loading model {model_name}...", "info")
            
            # Get model information
            result = subprocess.run(["ollama", "show", "--modelfile", model_name], 
                                  capture_output=True, text=True, timeout=15, encoding='utf-8')
            if result.returncode == 0:
                self.model_content = result.stdout
                self.info_text.delete(1.0, tk.END)
                self.info_text.insert(tk.END, result.stdout)
                
                # Load content into editor
                self.editor_text.delete(1.0, tk.END)
                self.editor_text.insert(tk.END, result.stdout)
                self.modified_content = result.stdout
                
                # Update model details
                self.model_name_var.set(model_name)
                # Try to get size and modification info
                try:
                    list_result = subprocess.run(["ollama", "list"], capture_output=True, text=True, encoding='utf-8')
                    if list_result.returncode == 0:
                        for line in list_result.stdout.strip().split('\n')[1:]:
                            parts = line.split()
                            if parts and parts[0] == model_name and len(parts) >= 4:
                                self.model_size_var.set(parts[2] if len(parts) > 2 else "Unknown")
                                self.model_modified_var.set(parts[3] if len(parts) > 3 else "Unknown")
                                break
                except:
                    self.model_size_var.set("Unknown")
                    self.model_modified_var.set("Unknown")
                
                # Load into advanced editor
                self.adv_editor_text.delete(1.0, tk.END)
                self.adv_editor_text.insert(tk.END, result.stdout)
                
                self.log_activity(f"Loaded model: {model_name}")
                self.update_status(f"Model {model_name} loaded successfully", "success")
            else:
                self.update_status(f"Failed to load model: {result.stderr}", "error")
        except subprocess.TimeoutExpired:
            self.update_status("Timeout while loading model", "error")
        except Exception as e:
            self.update_status(f"Error loading model: {str(e)}", "error")
    
    def save_changes(self):
        try:
            # Get modified content
            self.modified_content = self.editor_text.get(1.0, tk.END)
            
            # Save to temporary file
            temp_file = f"temp_modelfile_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            with open(temp_file, "w", encoding='utf-8') as f:
                f.write(self.modified_content)
            
            # Create new model from modified file
            model_name = self.model_var.get()
            new_model_name = f"{model_name.split(':')[0]}_modified:{datetime.now().strftime('%Y%m%d')}"
            
            self.update_status(f"Saving model as {new_model_name}...", "info")
            
            result = subprocess.run(["ollama", "create", new_model_name, "-f", temp_file], 
                                  capture_output=True, text=True, timeout=30, encoding='utf-8')
            
            # Clean up temp file
            if os.path.exists(temp_file):
                os.remove(temp_file)
            
            if result.returncode == 0:
                self.log_activity(f"Created model: {new_model_name}")
                self.update_status(f"Model saved as {new_model_name} successfully", "success")
                messagebox.showinfo("Success", f"Model saved as {new_model_name} successfully!")
                self.load_models_list()  # Refresh models list
            else:
                self.update_status(f"Failed to save model: {result.stderr}", "error")
                messagebox.showerror("Error", f"Failed to save model: {result.stderr}")
        except subprocess.TimeoutExpired:
            self.update_status("Timeout while saving model", "error")
        except Exception as e:
            self.update_status(f"Error saving model: {str(e)}", "error")
            messagebox.showerror("Error", f"Failed to save model: {str(e)}")
    
    def export_new_model(self):
        try:
            # Get modified content
            self.modified_content = self.editor_text.get(1.0, tk.END)
            
            # Ask for new model name
            new_name = simpledialog.askstring("New Model", "Enter new model name:")
            if not new_name:
                return
            
            # Validate model name
            if not re.match(r"^[a-zA-Z0-9_\-.:]+$", new_name):
                messagebox.showerror("Invalid Name", "Model name can only contain letters, numbers, underscores, hyphens, periods, and colons.")
                return
            
            # Save to temporary file
            temp_file = f"temp_modelfile_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            with open(temp_file, "w", encoding='utf-8') as f:
                f.write(self.modified_content)
            
            self.update_status(f"Creating model {new_name}...", "info")
            
            # Create new model from modified file
            result = subprocess.run(["ollama", "create", new_name, "-f", temp_file], 
                                  capture_output=True, text=True, timeout=30, encoding='utf-8')
            
            # Clean up temp file
            if os.path.exists(temp_file):
                os.remove(temp_file)
            
            if result.returncode == 0:
                self.log_activity(f"Created model: {new_name}")
                self.update_status(f"New model {new_name} created successfully", "success")
                messagebox.showinfo("Success", f"New model {new_name} created successfully!")
                self.load_models_list()  # Refresh models list
            else:
                self.update_status(f"Failed to create model: {result.stderr}", "error")
                messagebox.showerror("Error", f"Failed to create model: {result.stderr}")
        except subprocess.TimeoutExpired:
            self.update_status("Timeout while creating model", "error")
        except Exception as e:
            self.update_status(f"Error creating model: {str(e)}", "error")
            messagebox.showerror("Error", f"Failed to create model: {str(e)}")
    
    def validate_model(self):
        try:
            # Get modified content
            content = self.editor_text.get(1.0, tk.END)
            
            # Basic validation - check for required sections
            required_sections = ["FROM", "TEMPLATE"]
            missing_sections = []
            
            for section in required_sections:
                if not re.search(rf"^\s*{section}\s+", content, re.MULTILINE):
                    missing_sections.append(section)
            
            if missing_sections:
                messagebox.showwarning("Validation Warning", 
                                     f"Missing required sections: {', '.join(missing_sections)}")
                self.update_status(f"Validation warning: missing sections", "warning")
            else:
                messagebox.showinfo("Validation Success", "Model file appears to be valid!")
                self.update_status("Model validation passed", "success")
                
        except Exception as e:
            self.update_status(f"Error during validation: {str(e)}", "error")
            messagebox.showerror("Error", f"Error during validation: {str(e)}")
    
    def export_backup(self):
        try:
            # Get current content
            content = self.editor_text.get(1.0, tk.END)
            
            # Ask user for save location
            filename = filedialog.asksaveasfilename(
                defaultextension=".modelfile",
                filetypes=[("Model Files", "*.modelfile"), ("All Files", "*.*")],
                title="Export Model Backup"
            )
            
            if filename:
                # Save content to file
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                self.update_status(f"Model backup exported to {filename}", "success")
                messagebox.showinfo("Success", f"Model backup exported successfully to:\n{filename}")
            
        except Exception as e:
            self.update_status(f"Error exporting backup: {str(e)}", "error")
            messagebox.showerror("Error", f"Failed to export backup: {str(e)}")
    
    def apply_parameters(self):
        # Get parameters from tree view
        params = {}
        for child in self.params_tree.get_children():
            item = self.params_tree.item(child)
            param_name = child
            param_value = item['values'][0] if item['values'] else ""
            params[param_name] = param_value
        
        # Apply to advanced editor (simplified)
        current_content = self.adv_editor_text.get(1.0, tk.END)
        
        # Add parameter comments
        param_comment = "# Parameters applied:\n"
        for name, value in params.items():
            param_comment += f"# {name}: {value}\n"
        
        # Insert at beginning
        self.adv_editor_text.delete(1.0, tk.END)
        self.adv_editor_text.insert(1.0, param_comment + "\n" + current_content)
        
        self.update_status("Parameters applied to advanced editor", "success")
    
    def generate_template(self):
        template = """# Ollama Model Template
# Generated by NeuralForge - Advanced Ollama Editor

FROM llama3.2

# System message
SYSTEM \"\"\"
You are a helpful AI assistant.
\"\"\"

# Template for chat
TEMPLATE \"\"{{ if .System }}<|start|>system
{{ .System }}<|end|>
{{ end }}<|start|>user
{{ .Prompt }}<|end|>
<|start|>assistant
{{ .Response }}<|end|>\"\"\"

# Parameters
PARAMETER temperature 0.7
PARAMETER top_p 0.9
PARAMETER repeat_penalty 1.1
PARAMETER seed 42
PARAMETER num_ctx 2048
PARAMETER num_predict 512
PARAMETER stop \"\"\"\"\"\"

# Example usage:
# ollama create mymodel -f Modelfile
"""
        
        self.adv_editor_text.delete(1.0, tk.END)
        self.adv_editor_text.insert(1.0, template)
        self.update_status("Template generated", "success")
    
    def send_message(self):
        user_message = self.user_input.get(1.0, tk.END).strip()
        if not user_message:
            return
            
        model_name = self.test_model_var.get()
        if not model_name:
            self.update_status("No model selected for chat", "warning")
            return
        
        # Display user message with styling
        self.chat_display.insert(tk.END, f"You: {user_message}\n\n", "user")
        self.chat_display.tag_configure("user", foreground=self.colors["accent_secondary"], font=("Segoe UI", 12, "bold"))
        self.user_input.delete(1.0, tk.END)
        
        # Show thinking indicator with styling
        self.chat_display.insert(tk.END, "Model is thinking...\n", "thinking")
        self.chat_display.tag_configure("thinking", foreground=self.colors["accent_primary"], font=("Segoe UI", 11, "italic"))
        self.chat_display.see(tk.END)
        self.root.update()
        
        # Process in separate thread to avoid blocking UI
        threading.Thread(target=self.process_message, args=(user_message, model_name), 
                        daemon=True).start()
    
    def process_message(self, message, model_name):
        try:
            self.update_status(f"Processing message with {model_name}...", "info")
            
            # Run ollama with the message
            result = subprocess.run(["ollama", "run", model_name, message], 
                                  capture_output=True, text=True, timeout=60, encoding='utf-8')
            
            if result.returncode == 0:
                response = result.stdout
                # Update chat display in main thread
                self.root.after(0, self.display_response, response)
                self.update_status("Message processed successfully", "success")
            else:
                error_msg = f"Error: {result.stderr}"
                self.root.after(0, self.display_response, error_msg)
                self.update_status("Error processing message", "error")
        except subprocess.TimeoutExpired:
            error_msg = "Error: Request timed out"
            self.root.after(0, self.display_response, error_msg)
            self.update_status("Request timed out", "error")
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, self.display_response, error_msg)
            self.update_status(f"Error: {str(e)}", "error")
    
    def display_response(self, response):
        # Remove "thinking" indicator
        self.chat_display.delete(f"{float(self.chat_display.index(tk.END)) - 2.0}", tk.END)
        
        # Display response with styling
        self.chat_display.insert(tk.END, f"Model: {response}\n\n", "model")
        self.chat_display.tag_configure("model", foreground=self.colors["text_primary"], font=("Segoe UI", 12))
        self.chat_display.see(tk.END)
    
    def on_enter_pressed(self, event):
        # If Shift is pressed, insert a new line
        if event.state & 0x1:
            self.user_input.insert(tk.INSERT, "\n")
            return "break"
        else:
            # Otherwise, send the message
            self.send_message()
            return "break"
    
    def highlight_syntax(self, event=None):
        # Clear existing tags
        for tag in ["keyword", "string", "comment", "section"]:
            self.editor_text.tag_remove(tag, "1.0", tk.END)
        
        # Define patterns
        keywords = ["FROM", "SYSTEM", "TEMPLATE", "PARAMETER", "ADAPTER", "LICENSE"]
        sections = ["FROM", "SYSTEM", "TEMPLATE", "PARAMETER", "ADAPTER", "LICENSE"]
        
        content = self.editor_text.get("1.0", tk.END)
        
        # Highlight sections
        for section in sections:
            start = 0
            while True:
                pos = content.find(section, start)
                if pos == -1:
                    break
                # Check if it's at the beginning of a line (ignoring whitespace)
                line_start = content.rfind('\n', 0, pos) + 1
                line_content = content[line_start:pos]
                if line_content.strip() == "":
                    start_pos = f"1.0 + {pos} chars"
                    end_pos = f"1.0 + {pos + len(section)} chars"
                    self.editor_text.tag_add("section", start_pos, end_pos)
                start = pos + 1
        
        # Highlight keywords
        for keyword in keywords:
            start = 0
            while True:
                pos = content.find(keyword, start)
                if pos == -1:
                    break
                start_pos = f"1.0 + {pos} chars"
                end_pos = f"1.0 + {pos + len(keyword)} chars"
                # Only highlight if not already highlighted as section
                if not self.editor_text.tag_nextrange("section", start_pos, end_pos):
                    self.editor_text.tag_add("keyword", start_pos, end_pos)
                start = pos + 1
        
        # Highlight comments
        lines = content.split('\n')
        line_num = 1
        for line in lines:
            if line.strip().startswith('#'):
                start_pos = f"{line_num}.0"
                end_pos = f"{line_num}.{len(line)}"
                self.editor_text.tag_add("comment", start_pos, end_pos)
            line_num += 1
    
    def log_activity(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.activity_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.activity_text.see(tk.END)
    
    def update_status(self, message, type="info"):
        self.status_var.set(message)
        # Update status color based on type
        if type == "success":
            self.status_bar.configure(foreground=self.colors["success"])
        elif type == "warning":
            self.status_bar.configure(foreground=self.colors["warning"])
        elif type == "error":
            self.status_bar.configure(foreground=self.colors["error"])
        else:
            self.status_bar.configure(foreground=self.colors["text_secondary"])
    
    def animate_status(self):
        # Animate status bar color
        if self.animation_id:
            self.root.after_cancel(self.animation_id)
        
        current_color = self.pulse_colors[self.pulse_index]
        self.status_bar.configure(background=current_color)
        self.pulse_index = (self.pulse_index + 1) % len(self.pulse_colors)
        
        # Continue animation
        self.animation_id = self.root.after(1000, self.animate_status)

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedOllamaEditor(root)
    root.mainloop()