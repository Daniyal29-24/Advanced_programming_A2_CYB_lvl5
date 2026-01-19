# main.py
"""
Pokemon Data Explorer - A Tkinter Application
Author: Student Name
Date: January 2024

This application uses the PokeAPI (https://pokeapi.co/) to retrieve and display
Pokemon information. The application demonstrates OOP principles, event handling,
multiple search options, and a multi-page GUI design.

References:
- PokeAPI Documentation: https://pokeapi.co/docs/v2
- Tkinter Documentation: https://docs.python.org/3/library/tkinter.html
- Code structure inspired by: Real Python Tkinter tutorials
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests
import json
from PIL import Image, ImageTk
import io
from datetime import datetime
import threading

class PokemonApp:
    """Main application class for Pokemon Data Explorer"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Pokemon Data Explorer")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        # Style configuration
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure colors
        self.colors = {
            'primary': '#3d7dca',  # Pokemon blue
            'secondary': '#ffcb05', # Pokemon yellow
            'accent': '#cc0000',    # Pokemon red
            'bg': '#f0f0f0',
            'card_bg': '#ffffff'
        }
        
        # Current Pokemon data
        self.current_pokemon = None
        self.pokemon_list = []
        
        # Setup GUI
        self.setup_menu()
        self.setup_frames()
        self.show_home_page()
        
    def setup_menu(self):
        """Create the application menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Home", command=self.show_home_page)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Search menu
        search_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Search", menu=search_menu)
        search_menu.add_command(label="By Name", command=self.show_search_page)
        search_menu.add_command(label="By Type", command=self.show_type_search_page)
        search_menu.add_command(label="By ID", command=self.show_id_search_page)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
        help_menu.add_command(label="About", command=self.show_about)
        
    def setup_frames(self):
        """Setup main container and frames for different pages"""
        # Main container
        self.main_container = ttk.Frame(self.root)
        self.main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create frames for different pages
        self.frames = {}
        
        pages = ['home', 'search', 'type_search', 'id_search', 'results', 'list']
        
        for page in pages:
            frame = ttk.Frame(self.main_container)
            self.frames[page] = frame
            frame.grid(row=0, column=0, sticky='nsew')
            
        # Configure grid
        self.main_container.grid_columnconfigure(0, weight=1)
        self.main_container.grid_rowconfigure(0, weight=1)
        
    def show_frame(self, page_name):
        """Show a specific frame"""
        frame = self.frames[page_name]
        frame.tkraise()
        
    def show_home_page(self):
        """Display the home page"""
        self.clear_frame(self.frames['home'])
        
        # Header
        header_frame = ttk.Frame(self.frames['home'])
        header_frame.pack(fill='x', pady=(0, 20))
        
        title_label = tk.Label(
            header_frame,
            text="Pokemon Data Explorer",
            font=('Arial', 24, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['bg']
        )
        title_label.pack(pady=10)
        
        # Welcome message
        welcome_text = """Welcome to the Pokemon Data Explorer!
        
This application allows you to search and explore information about Pokemon
from the PokeAPI database. You can:
• Search Pokemon by name
• Browse Pokemon by type
• Look up Pokemon by ID
• View detailed statistics and information
        
Get started by choosing a search option below:"""
        
        welcome_label = tk.Label(
            self.frames['home'],
            text=welcome_text,
            font=('Arial', 12),
            justify='left',
            bg=self.colors['bg']
        )
        welcome_label.pack(pady=20, padx=20)
        
        # Button frame
        button_frame = ttk.Frame(self.frames['home'])
        button_frame.pack(pady=30)
        
        # Create buttons
        buttons = [
            ("🔍 Search by Name", self.show_search_page),
            ("⚡ Browse by Type", self.show_type_search_page),
            ("#️⃣ Search by ID", self.show_id_search_page),
            ("📋 View Pokemon List", self.show_pokemon_list)
        ]
        
        for text, command in buttons:
            btn = tk.Button(
                button_frame,
                text=text,
                command=command,
                font=('Arial', 12),
                bg=self.colors['secondary'],
                fg='black',
                padx=20,
                pady=10,
                relief='raised',
                cursor='hand2'
            )
            btn.pack(pady=5, fill='x')
            
        # Footer
        footer_label = tk.Label(
            self.frames['home'],
            text="Data provided by PokeAPI.co",
            font=('Arial', 10, 'italic'),
            fg='gray',
            bg=self.colors['bg']
        )
        footer_label.pack(side='bottom', pady=10)
        
        self.show_frame('home')
        
    def show_search_page(self):
        """Display the search by name page"""
        self.clear_frame(self.frames['search'])
        
        # Header
        header_label = tk.Label(
            self.frames['search'],
            text="Search Pokemon by Name",
            font=('Arial', 20, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['bg']
        )
        header_label.pack(pady=20)
        
        # Search frame
        search_frame = ttk.Frame(self.frames['search'])
        search_frame.pack(pady=20, padx=50, fill='x')
        
        # Entry label
        entry_label = tk.Label(
            search_frame,
            text="Enter Pokemon Name:",
            font=('Arial', 12),
            bg=self.colors['bg']
        )
        entry_label.grid(row=0, column=0, padx=5, pady=5, sticky='w')
        
        # Entry field
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=('Arial', 12),
            width=30
        )
        search_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        search_entry.bind('<Return>', lambda e: self.search_pokemon_by_name())
        
        # Search button
        search_btn = tk.Button(
            search_frame,
            text="Search",
            command=self.search_pokemon_by_name,
            font=('Arial', 12),
            bg=self.colors['primary'],
            fg='white',
            padx=20
        )
        search_btn.grid(row=0, column=2, padx=10, pady=5)
        
        # Example label
        example_label = tk.Label(
            self.frames['search'],
            text="Examples: pikachu, charizard, bulbasaur, mewtwo",
            font=('Arial', 10, 'italic'),
            fg='gray',
            bg=self.colors['bg']
        )
        example_label.pack(pady=5)
        
        # Back button
        back_btn = tk.Button(
            self.frames['search'],
            text="← Back to Home",
            command=self.show_home_page,
            font=('Arial', 10),
            bg=self.colors['secondary'],
            fg='black'
        )
        back_btn.pack(pady=20)
        
        self.show_frame('search')
        
    def show_type_search_page(self):
        """Display the search by type page"""
        self.clear_frame(self.frames['type_search'])
        
        # Header
        header_label = tk.Label(
            self.frames['type_search'],
            text="Browse Pokemon by Type",
            font=('Arial', 20, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['bg']
        )
        header_label.pack(pady=20)
        
        # Instructions
        instructions = "Select a Pokemon type to see all Pokemon of that type:"
        instr_label = tk.Label(
            self.frames['type_search'],
            text=instructions,
            font=('Arial', 12),
            bg=self.colors['bg']
        )
        instr_label.pack(pady=10)
        
        # Type buttons frame
        types_frame = ttk.Frame(self.frames['type_search'])
        types_frame.pack(pady=20, padx=20)
        
        # Pokemon types with colors
        pokemon_types = {
            'normal': '#A8A878', 'fire': '#F08030', 'water': '#6890F0',
            'electric': '#F8D030', 'grass': '#78C850', 'ice': '#98D8D8',
            'fighting': '#C03028', 'poison': '#A040A0', 'ground': '#E0C068',
            'flying': '#A890F0', 'psychic': '#F85888', 'bug': '#A8B820',
            'rock': '#B8A038', 'ghost': '#705898', 'dragon': '#7038F8',
            'dark': '#705848', 'steel': '#B8B8D0', 'fairy': '#EE99AC'
        }
        
        # Create type buttons
        row, col = 0, 0
        for type_name, color in pokemon_types.items():
            btn = tk.Button(
                types_frame,
                text=type_name.title(),
                command=lambda t=type_name: self.search_pokemon_by_type(t),
                font=('Arial', 10, 'bold'),
                bg=color,
                fg='white',
                width=12,
                height=2,
                relief='raised',
                cursor='hand2'
            )
            btn.grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 3:
                col = 0
                row += 1
        
        # Back button
        back_btn = tk.Button(
            self.frames['type_search'],
            text="← Back to Home",
            command=self.show_home_page,
            font=('Arial', 10),
            bg=self.colors['secondary'],
            fg='black'
        )
        back_btn.pack(pady=30)
        
        self.show_frame('type_search')
        
    def show_id_search_page(self):
        """Display the search by ID page"""
        self.clear_frame(self.frames['id_search'])
        
        # Header
        header_label = tk.Label(
            self.frames['id_search'],
            text="Search Pokemon by ID",
            font=('Arial', 20, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['bg']
        )
        header_label.pack(pady=20)
        
        # Search frame
        search_frame = ttk.Frame(self.frames['id_search'])
        search_frame.pack(pady=20, padx=50, fill='x')
        
        # Entry label
        entry_label = tk.Label(
            search_frame,
            text="Enter Pokemon ID (1-1025):",
            font=('Arial', 12),
            bg=self.colors['bg']
        )
        entry_label.grid(row=0, column=0, padx=5, pady=5, sticky='w')
        
        # Entry field
        self.id_var = tk.StringVar()
        id_entry = ttk.Entry(
            search_frame,
            textvariable=self.id_var,
            font=('Arial', 12),
            width=30
        )
        id_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        id_entry.bind('<Return>', lambda e: self.search_pokemon_by_id())
        
        # Random button
        random_btn = tk.Button(
            search_frame,
            text="Random Pokemon",
            command=self.get_random_pokemon,
            font=('Arial', 12),
            bg=self.colors['accent'],
            fg='white',
            padx=10
        )
        random_btn.grid(row=0, column=2, padx=5, pady=5)
        
        # Search button
        search_btn = tk.Button(
            search_frame,
            text="Search",
            command=self.search_pokemon_by_id,
            font=('Arial', 12),
            bg=self.colors['primary'],
            fg='white',
            padx=20
        )
        search_btn.grid(row=0, column=3, padx=10, pady=5)
        
        # Example label
        example_label = tk.Label(
            self.frames['id_search'],
            text="Pokemon IDs range from 1 (Bulbasaur) to 1025 (Iron Valiant)",
            font=('Arial', 10, 'italic'),
            fg='gray',
            bg=self.colors['bg']
        )
        example_label.pack(pady=5)
        
        # Back button
        back_btn = tk.Button(
            self.frames['id_search'],
            text="← Back to Home",
            command=self.show_home_page,
            font=('Arial', 10),
            bg=self.colors['secondary'],
            fg='black'
        )
        back_btn.pack(pady=20)
        
        self.show_frame('id_search')
        
    def show_pokemon_list(self, pokemon_list=None):
        """Display a list of Pokemon"""
        self.clear_frame(self.frames['list'])
        
        if pokemon_list is None:
            pokemon_list = self.pokemon_list
            
        # Header
        header_label = tk.Label(
            self.frames['list'],
            text=f"Pokemon List ({len(pokemon_list)} found)",
            font=('Arial', 20, 'bold'),
            fg=self.colors['primary'],
            bg=self.colors['bg']
        )
        header_label.pack(pady=10)
        
        # Create scrolled text widget for display
        text_area = scrolledtext.ScrolledText(
            self.frames['list'],
            wrap=tk.WORD,
            width=80,
            height=25,
            font=('Courier', 10)
        )
        text_area.pack(pady=10, padx=20, fill='both', expand=True)
        
        # Insert Pokemon list
        text_area.insert(tk.INSERT, "ID  | Name\n")
        text_area.insert(tk.INSERT, "="*40 + "\n")
        
        for i, pokemon in enumerate(pokemon_list, 1):
            if isinstance(pokemon, dict):
                name = pokemon.get('name', 'Unknown').title()
                poke_id = pokemon.get('id', i)
                text_area.insert(tk.INSERT, f"{poke_id:4d} | {name}\n")
            else:
                text_area.insert(tk.INSERT, f"{i:4d} | {pokemon.title()}\n")
        
        text_area.configure(state='disabled')
        
        # Back button
        back_btn = tk.Button(
            self.frames['list'],
            text="← Back to Home",
            command=self.show_home_page,
            font=('Arial', 10),
            bg=self.colors['secondary'],
            fg='black'
        )
        back_btn.pack(pady=10)
        
        self.show_frame('list')
        
    def show_results_page(self, pokemon_data):
        """Display the results page with Pokemon information"""
        self.clear_frame(self.frames['results'])
        self.current_pokemon = pokemon_data
        
        # Main container
        main_frame = ttk.Frame(self.frames['results'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Left panel - Image and basic info
        left_frame = ttk.Frame(main_frame)
        left_frame.pack(side='left', fill='both', padx=(0, 20))
        
        # Pokemon name and ID
        name_label = tk.Label(
            left_frame,
            text=pokemon_data['name'].title(),
            font=('Arial', 24, 'bold'),
            fg=self.colors['primary']
        )
        name_label.pack(pady=(0, 5))
        
        id_label = tk.Label(
            left_frame,
            text=f"ID: #{pokemon_data['id']}",
            font=('Arial', 14),
            fg='gray'
        )
        id_label.pack(pady=(0, 20))
        
        # Pokemon image
        try:
            response = requests.get(pokemon_data['sprites']['front_default'])
            image_data = response.content
            image = Image.open(io.BytesIO(image_data))
            image = image.resize((200, 200), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            
            image_label = tk.Label(left_frame, image=photo)
            image_label.image = photo  # Keep reference
            image_label.pack(pady=10)
        except:
            no_image_label = tk.Label(
                left_frame,
                text="Image not available",
                font=('Arial', 12),
                fg='gray'
            )
            no_image_label.pack(pady=50)
        
        # Type badges
        type_frame = ttk.Frame(left_frame)
        type_frame.pack(pady=10)
        
        for i, type_info in enumerate(pokemon_data['types']):
            type_name = type_info['type']['name']
            color = self.get_type_color(type_name)
            
            type_badge = tk.Label(
                type_frame,
                text=type_name.upper(),
                font=('Arial', 10, 'bold'),
                bg=color,
                fg='white',
                padx=10,
                pady=3
            )
            type_badge.pack(side='left', padx=2)
        
        # Right panel - Detailed information
        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side='left', fill='both', expand=True)
        
        # Create notebook for tabs
        notebook = ttk.Notebook(right_frame)
        notebook.pack(fill='both', expand=True)
        
        # Stats tab
        stats_frame = ttk.Frame(notebook)
        notebook.add(stats_frame, text="Statistics")
        
        # Create progress bars for stats
        for stat in pokemon_data['stats']:
            stat_name = stat['stat']['name'].replace('-', ' ').title()
            stat_value = stat['base_stat']
            max_value = 255  # Max stat value in Pokemon
            
            # Stat frame
            stat_frame = ttk.Frame(stats_frame)
            stat_frame.pack(fill='x', pady=5)
            
            # Stat name and value
            name_label = tk.Label(
                stat_frame,
                text=f"{stat_name}:",
                font=('Arial', 10, 'bold'),
                width=15,
                anchor='w'
            )
            name_label.pack(side='left', padx=(0, 10))
            
            value_label = tk.Label(
                stat_frame,
                text=str(stat_value),
                font=('Arial', 10),
                width=5
            )
            value_label.pack(side='left')
            
            # Progress bar
            progress = ttk.Progressbar(
                stat_frame,
                length=200,
                maximum=max_value,
                value=stat_value
            )
            progress.pack(side='left', padx=10)
            
            # Percentage
            percentage = (stat_value / max_value) * 100
            perc_label = tk.Label(
                stat_frame,
                text=f"{percentage:.1f}%",
                font=('Arial', 9),
                width=8
            )
            perc_label.pack(side='left')
        
        # Info tab
        info_frame = ttk.Frame(notebook)
        notebook.add(info_frame, text="Information")
        
        info_text = f"""
Height: {pokemon_data['height'] / 10:.1f} m
Weight: {pokemon_data['weight'] / 10:.1f} kg
Base Experience: {pokemon_data.get('base_experience', 'N/A')}

Abilities:
"""
        for ability in pokemon_data['abilities']:
            info_text += f"  • {ability['ability']['name'].replace('-', ' ').title()}\n"
            
        info_text += f"\nMoves Known: {len(pokemon_data['moves'])}"
        
        info_label = tk.Label(
            info_frame,
            text=info_text,
            font=('Courier', 11),
            justify='left',
            anchor='w'
        )
        info_label.pack(pady=20, padx=20, anchor='w')
        
        # Buttons frame at bottom
        button_frame = ttk.Frame(self.frames['results'])
        button_frame.pack(side='bottom', pady=10)
        
        # Navigation buttons
        prev_btn = tk.Button(
            button_frame,
            text="◀ Previous",
            command=lambda: self.search_pokemon_by_id(pokemon_data['id'] - 1),
            font=('Arial', 10),
            bg=self.colors['secondary'],
            fg='black',
            state='normal' if pokemon_data['id'] > 1 else 'disabled'
        )
        prev_btn.pack(side='left', padx=5)
        
        home_btn = tk.Button(
            button_frame,
            text="Home",
            command=self.show_home_page,
            font=('Arial', 10),
            bg=self.colors['primary'],
            fg='white'
        )
        home_btn.pack(side='left', padx=5)
        
        next_btn = tk.Button(
            button_frame,
            text="Next ▶",
            command=lambda: self.search_pokemon_by_id(pokemon_data['id'] + 1),
            font=('Arial', 10),
            bg=self.colors['secondary'],
            fg='black'
        )
        next_btn.pack(side='left', padx=5)
        
        # Save JSON button
        save_btn = tk.Button(
            button_frame,
            text="Save Data",
            command=self.save_pokemon_data,
            font=('Arial', 10),
            bg='green',
            fg='white'
        )
        save_btn.pack(side='left', padx=20)
        
        self.show_frame('results')
        
    def search_pokemon_by_name(self):
        """Search for a Pokemon by name"""
        name = self.search_var.get().strip().lower()
        
        if not name:
            messagebox.showwarning("Input Error", "Please enter a Pokemon name!")
            return
            
        # Show loading
        self.show_loading("Searching for Pokemon...")
        
        # Run API call in separate thread
        threading.Thread(target=self._search_by_name_thread, args=(name,)).start()
        
    def _search_by_name_thread(self, name):
        """Thread function for name search"""
        try:
            response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name}")
            
            if response.status_code == 200:
                pokemon_data = response.json()
                self.root.after(0, self.show_results_page, pokemon_data)
            else:
                self.root.after(0, messagebox.showerror, 
                              "Not Found", 
                              f"Pokemon '{name.title()}' not found!")
        except requests.exceptions.RequestException:
            self.root.after(0, messagebox.showerror, 
                          "Connection Error", 
                          "Could not connect to PokeAPI")
        finally:
            self.root.after(0, self.hide_loading)
            
    def search_pokemon_by_type(self, type_name):
        """Search for Pokemon by type"""
        self.show_loading(f"Loading {type_name} Pokemon...")
        
        threading.Thread(target=self._search_by_type_thread, args=(type_name,)).start()
        
    def _search_by_type_thread(self, type_name):
        """Thread function for type search"""
        try:
            response = requests.get(f"https://pokeapi.co/api/v2/type/{type_name}")
            
            if response.status_code == 200:
                type_data = response.json()
                pokemon_list = [p['pokemon']['name'] for p in type_data['pokemon'][:50]]
                self.pokemon_list = pokemon_list
                self.root.after(0, self.show_pokemon_list, pokemon_list)
            else:
                self.root.after(0, messagebox.showerror, 
                              "Error", 
                              f"Could not load {type_name} Pokemon")
        except requests.exceptions.RequestException:
            self.root.after(0, messagebox.showerror, 
                          "Connection Error", 
                          "Could not connect to PokeAPI")
        finally:
            self.root.after(0, self.hide_loading)
            
    def search_pokemon_by_id(self, poke_id=None):
        """Search for a Pokemon by ID"""
        if poke_id is None:
            try:
                poke_id = int(self.id_var.get().strip())
            except ValueError:
                messagebox.showwarning("Input Error", "Please enter a valid number!")
                return
                
        if poke_id < 1 or poke_id > 1025:
            messagebox.showwarning("Range Error", "Pokemon ID must be between 1 and 1025")
            return
            
        self.show_loading(f"Loading Pokemon #{poke_id}...")
        
        threading.Thread(target=self._search_by_id_thread, args=(poke_id,)).start()
        
    def _search_by_id_thread(self, poke_id):
        """Thread function for ID search"""
        try:
            response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{poke_id}")
            
            if response.status_code == 200:
                pokemon_data = response.json()
                self.root.after(0, self.show_results_page, pokemon_data)
            else:
                self.root.after(0, messagebox.showerror, 
                              "Not Found", 
                              f"Pokemon with ID #{poke_id} not found!")
        except requests.exceptions.RequestException:
            self.root.after(0, messagebox.showerror, 
                          "Connection Error", 
                          "Could not connect to PokeAPI")
        finally:
            self.root.after(0, self.hide_loading)
            
    def get_random_pokemon(self):
        """Get a random Pokemon"""
        import random
        random_id = random.randint(1, 1025)
        self.id_var.set(str(random_id))
        self.search_pokemon_by_id(random_id)
        
    def get_type_color(self, type_name):
        """Get color for Pokemon type"""
        type_colors = {
            'normal': '#A8A878', 'fire': '#F08030', 'water': '#6890F0',
            'electric': '#F8D030', 'grass': '#78C850', 'ice': '#98D8D8',
            'fighting': '#C03028', 'poison': '#A040A0', 'ground': '#E0C068',
            'flying': '#A890F0', 'psychic': '#F85888', 'bug': '#A8B820',
            'rock': '#B8A038', 'ghost': '#705898', 'dragon': '#7038F8',
            'dark': '#705848', 'steel': '#B8B8D0', 'fairy': '#EE99AC'
        }
        return type_colors.get(type_name, '#68A090')
        
    def save_pokemon_data(self):
        """Save current Pokemon data to JSON file"""
        if not self.current_pokemon:
            return
            
        filename = f"pokemon_{self.current_pokemon['name']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.current_pokemon, f, indent=2)
            messagebox.showinfo("Success", f"Data saved to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file: {str(e)}")
            
    def show_loading(self, message="Loading..."):
        """Show loading screen"""
        self.loading_window = tk.Toplevel(self.root)
        self.loading_window.title("Loading")
        self.loading_window.geometry("300x150")
        self.loading_window.transient(self.root)
        self.loading_window.grab_set()
        
        # Center the window
        self.loading_window.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 150
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 75
        self.loading_window.geometry(f"+{x}+{y}")
        
        # Loading label
        loading_label = tk.Label(
            self.loading_window,
            text=message,
            font=('Arial', 12)
        )
        loading_label.pack(pady=40)
        
        # Progress bar
        self.loading_progress = ttk.Progressbar(
            self.loading_window,
            mode='indeterminate',
            length=200
        )
        self.loading_progress.pack(pady=10)
        self.loading_progress.start(10)
        
    def hide_loading(self):
        """Hide loading screen"""
        if hasattr(self, 'loading_window'):
            self.loading_progress.stop()
            self.loading_window.destroy()
            
    def show_instructions(self):
        """Show application instructions"""
        instructions = """POKEMON DATA EXPLORER - INSTRUCTIONS

1. HOME PAGE:
   - Use the buttons to choose your search method

2. SEARCH BY NAME:
   - Enter a Pokemon name (e.g., 'pikachu')
   - Press Enter or click Search

3. BROWSE BY TYPE:
   - Click on any type button to see all Pokemon of that type
   - Click on any Pokemon in the list to view details

4. SEARCH BY ID:
   - Enter a Pokemon ID (1-1025)
   - Use 'Random Pokemon' for a surprise!
   - Use Previous/Next buttons to navigate

5. RESULTS PAGE:
   - View Pokemon image, stats, and information
   - Use tabs to switch between Statistics and Info
   - Save data using the 'Save Data' button

6. NAVIGATION:
   - Use the menu bar for quick access
   - Use Back buttons to return to previous screens
   - Use Home button to return to main menu

TIPS:
- Names are case-insensitive
- Use partial names if unsure of spelling
- Internet connection is required for API calls"""

        messagebox.showinfo("Instructions", instructions)
        
    def show_about(self):
        """Show about dialog"""
        about_text = """POKEMON DATA EXPLORER

Version: 1.0
Author: Student Name
Course: CodeLab II

This application demonstrates:
- Object-Oriented Programming with Tkinter
- API integration with PokeAPI
- Multi-page GUI design
- Event handling and threading
- Data visualization

Data Source: https://pokeapi.co/

© 2024 All Pokemon data is property of Nintendo/Creatures Inc./GAME FREAK inc."""

        messagebox.showinfo("About", about_text)
        
    def clear_frame(self, frame):
        """Clear all widgets from a frame"""
        for widget in frame.winfo_children():
            widget.destroy()

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = PokemonApp(root)
    
    # Center window on screen
    root.update_idletasks()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    window_width = root.winfo_width()
    window_height = root.winfo_height()
    x = (screen_width // 2) - (window_width // 2)
    y = (screen_height // 2) - (window_height // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()