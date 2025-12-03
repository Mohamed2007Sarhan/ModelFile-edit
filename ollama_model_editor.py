import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext, simpledialog
import subprocess
import json
import os
import threading
from datetime import datetime

class OllamaModelEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Ollama Model Editor")
        self.root.geometry("1200x800")
        self.root.configure(bg="#121212")
        
        # Configure style for dark theme
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # Custom colors for sleek dark theme
        self.bg_color = "#121212"
        self.fg_color = "#E0E0E0"
        self.accent_color = "#BB86FC"
        self.button_color = "#3700B3"
        self.entry_color = "#333333"
        
        self.configure_styles()
        
        # Model information
        self.current_model = "gpt-oss:20b"
        self.model_content = ""
        self.modified_content = ""
        
        self.create_widgets()
        self.load_model_info()
        
    def configure_styles(self):
        # Configure button style
        self.style.configure("TButton", 
                           background=self.button_color,
                           foreground=self.fg_color,
                           borderwidth=0,
                           focusthickness=0,
                           focuscolor="none")
        self.style.map("TButton",
                      background=[('active', '#6200EE')])
        
        # Configure label style
        self.style.configure("TLabel",
                           background=self.bg_color,
                           foreground=self.fg_color)
        
        # Configure frame style
        self.style.configure("TFrame",
                           background=self.bg_color)
        
        # Configure entry style
        self.style.configure("TEntry",
                           fieldbackground=self.entry_color,
                           foreground=self.fg_color,
                           insertcolor=self.fg_color)
        
        # Configure combobox style
        self.style.configure("TCombobox",
                           fieldbackground=self.entry_color,
                           background=self.entry_color,
                           foreground=self.fg_color)
        
        # Configure notebook style
        self.style.configure("TNotebook",
                           background=self.bg_color)
        self.style.configure("TNotebook.Tab",
                           background=self.entry_color,
                           foreground=self.fg_color)
        self.style.map("TNotebook.Tab",
                      background=[('selected', self.button_color)],
                      foreground=[('selected', self.fg_color)])
    
    def create_widgets(self):
        # Create main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = ttk.Label(main_frame, text="Ollama Model Editor", 
                               font=("Arial", 24, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs
        self.create_model_tab()
        self.create_editor_tab()
        self.create_chat_tab()
        
    def create_model_tab(self):
        model_frame = ttk.Frame(self.notebook)
        self.notebook.add(model_frame, text="Model Info")
        
        # Model selection
        model_select_frame = ttk.Frame(model_frame)
        model_select_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(model_select_frame, text="Select Model:").pack(side=tk.LEFT)
        
        self.model_var = tk.StringVar(value=self.current_model)
        self.model_combo = ttk.Combobox(model_select_frame, textvariable=self.model_var, 
                                  values=["gpt-oss:20b"], width=30)
        self.model_combo.pack(side=tk.LEFT, padx=(10, 0))
        
        refresh_btn = ttk.Button(model_select_frame, text="Refresh Models", 
                                command=self.refresh_models)
        refresh_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        load_btn = ttk.Button(model_select_frame, text="Load Model", 
                             command=self.load_model_info)
        load_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # Model info display
        info_frame = ttk.LabelFrame(model_frame, text="Model Information")
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        self.info_text = scrolledtext.ScrolledText(info_frame, wrap=tk.WORD,
                                                  bg=self.entry_color, fg=self.fg_color,
                                                  insertbackground=self.fg_color)
        self.info_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
    def create_editor_tab(self):
        editor_frame = ttk.Frame(self.notebook)
        self.notebook.add(editor_frame, text="Model Editor")
        
        # Editor controls
        controls_frame = ttk.Frame(editor_frame)
        controls_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(controls_frame, text="Model File Editor:").pack(side=tk.LEFT)
        
        save_btn = ttk.Button(controls_frame, text="Save Changes", 
                             command=self.save_changes)
        save_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        export_btn = ttk.Button(controls_frame, text="Export as New Model", 
                               command=self.export_new_model)
        export_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Text editor
        editor_container = ttk.Frame(editor_frame)
        editor_container.pack(fill=tk.BOTH, expand=True)
        
        self.editor_text = scrolledtext.ScrolledText(editor_container, wrap=tk.WORD,
                                                    bg=self.entry_color, fg=self.fg_color,
                                                    insertbackground=self.fg_color,
                                                    font=("Consolas", 11))
        self.editor_text.pack(fill=tk.BOTH, expand=True)
        
    def create_chat_tab(self):
        chat_frame = ttk.Frame(self.notebook)
        self.notebook.add(chat_frame, text="Model Chat")
        
        # Chat controls
        chat_controls = ttk.Frame(chat_frame)
        chat_controls.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(chat_controls, text="Test your model:").pack(side=tk.LEFT)
        
        self.test_model_var = tk.StringVar(value=self.current_model)
        self.test_model_combo = ttk.Combobox(chat_controls, textvariable=self.test_model_var, 
                                       values=["gpt-oss:20b"], width=30)
        self.test_model_combo.pack(side=tk.LEFT, padx=(10, 0))
        
        refresh_test_btn = ttk.Button(chat_controls, text="Refresh", 
                                     command=self.refresh_test_models)
        refresh_test_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # Chat display
        chat_display_frame = ttk.LabelFrame(chat_frame, text="Chat History")
        chat_display_frame.pack(fill=tk.BOTH, expand=True)
        
        self.chat_display = scrolledtext.ScrolledText(chat_display_frame, wrap=tk.WORD,
                                                     bg=self.entry_color, fg=self.fg_color,
                                                     insertbackground=self.fg_color)
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # User input
        input_frame = ttk.Frame(chat_frame)
        input_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.user_input = scrolledtext.ScrolledText(input_frame, wrap=tk.WORD,
                                                   height=4,
                                                   bg=self.entry_color, fg=self.fg_color,
                                                   insertbackground=self.fg_color)
        self.user_input.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        send_btn = ttk.Button(input_frame, text="Send", command=self.send_message)
        send_btn.pack(side=tk.RIGHT, padx=(10, 0), ipady=10)
        
        # Bind Enter key to send message (but allow Shift+Enter for new line)
        self.user_input.bind("<Return>", self.on_enter_pressed)
        
    def refresh_models(self):
        try:
            result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')[1:]  # Skip header
                models = [line.split()[0] for line in lines if line.strip()]
                # Update combobox values
                self.model_combo['values'] = models
                messagebox.showinfo("Success", "Models refreshed successfully!")
            else:
                messagebox.showerror("Error", f"Failed to refresh models: {result.stderr}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to refresh models: {str(e)}")
    
    def load_model_info(self):
        model_name = self.model_var.get()
        try:
            # Get model information
            result = subprocess.run(["ollama", "show", "--modelfile", model_name], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                self.model_content = result.stdout
                self.info_text.delete(1.0, tk.END)
                self.info_text.insert(tk.END, result.stdout)
                
                # Load content into editor
                self.editor_text.delete(1.0, tk.END)
                self.editor_text.insert(tk.END, result.stdout)
                self.modified_content = result.stdout
                
                messagebox.showinfo("Success", f"Model {model_name} loaded successfully!")
            else:
                messagebox.showerror("Error", f"Failed to load model: {result.stderr}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load model: {str(e)}")
    
    def save_changes(self):
        try:
            # Get modified content
            self.modified_content = self.editor_text.get(1.0, tk.END)
            
            # Save to temporary file
            temp_file = f"temp_modelfile_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            with open(temp_file, "w") as f:
                f.write(self.modified_content)
            
            # Create new model from modified file
            model_name = self.model_var.get()
            new_model_name = f"{model_name.split(':')[0]}_modified:{datetime.now().strftime('%Y%m%d')}"
            
            result = subprocess.run(["ollama", "create", new_model_name, "-f", temp_file], 
                                  capture_output=True, text=True)
            
            # Clean up temp file
            if os.path.exists(temp_file):
                os.remove(temp_file)
            
            if result.returncode == 0:
                messagebox.showinfo("Success", f"Model saved as {new_model_name} successfully!")
            else:
                messagebox.showerror("Error", f"Failed to save model: {result.stderr}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save model: {str(e)}")
    
    def export_new_model(self):
        try:
            # Get modified content
            self.modified_content = self.editor_text.get(1.0, tk.END)
            
            # Ask for new model name
            new_name = simpledialog.askstring("New Model", "Enter new model name:")
            if not new_name:
                return
            
            # Save to temporary file
            temp_file = f"temp_modelfile_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            with open(temp_file, "w") as f:
                f.write(self.modified_content)
            
            # Create new model from modified file
            result = subprocess.run(["ollama", "create", new_name, "-f", temp_file], 
                                  capture_output=True, text=True)
            
            # Clean up temp file
            if os.path.exists(temp_file):
                os.remove(temp_file)
            
            if result.returncode == 0:
                messagebox.showinfo("Success", f"New model {new_name} created successfully!")
            else:
                messagebox.showerror("Error", f"Failed to create model: {result.stderr}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create model: {str(e)}")
    
    def refresh_test_models(self):
        try:
            result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')[1:]  # Skip header
                models = [line.split()[0] for line in lines if line.strip()]
                # Update combobox values
                self.test_model_combo['values'] = models
                messagebox.showinfo("Success", "Test models refreshed successfully!")
            else:
                messagebox.showerror("Error", f"Failed to refresh test models: {result.stderr}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to refresh test models: {str(e)}")
    
    def send_message(self):
        user_message = self.user_input.get(1.0, tk.END).strip()
        if not user_message:
            return
            
        model_name = self.test_model_var.get()
        
        # Display user message
        self.chat_display.insert(tk.END, f"You: {user_message}\n\n")
        self.user_input.delete(1.0, tk.END)
        
        # Process in separate thread to avoid blocking UI
        threading.Thread(target=self.process_message, args=(user_message, model_name), 
                        daemon=True).start()
    
    def process_message(self, message, model_name):
        try:
            # Run ollama with the message
            result = subprocess.run(["ollama", "run", model_name, message], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                response = result.stdout
                # Update chat display in main thread
                self.root.after(0, self.display_response, response)
            else:
                error_msg = f"Error: {result.stderr}"
                self.root.after(0, self.display_response, error_msg)
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, self.display_response, error_msg)
    
    def display_response(self, response):
        self.chat_display.insert(tk.END, f"Model: {response}\n\n")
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

if __name__ == "__main__":
    root = tk.Tk()
    app = OllamaModelEditor(root)
    root.mainloop()