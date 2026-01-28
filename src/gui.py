import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
from src.searcher import search_news
from src.storage import save_to_spreadsheet
from datetime import datetime

class NewsScraperApp:
    def __init__(self, root):
        self.root = root
        self.root.title("News Scraper App")
        self.root.geometry("600x450")
        
        # Styles
        style = ttk.Style()
        style.configure("TButton", padding=6)
        style.configure("TLabel", padding=5)

        # Main Layout
        self.main_frame = ttk.Frame(self.root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Keywords
        ttk.Label(self.main_frame, text="Keywords (space separated):").grid(row=0, column=0, sticky=tk.W)
        self.keywords_entry = ttk.Entry(self.main_frame, width=50)
        self.keywords_entry.grid(row=0, column=1, columnspan=2, pady=5, sticky=tk.W)

        # Region
        ttk.Label(self.main_frame, text="Region:").grid(row=1, column=0, sticky=tk.W)
        self.region_var = tk.StringVar(value="wt-wt")
        self.region_combo = ttk.Combobox(self.main_frame, textvariable=self.region_var, state="readonly")
        self.region_combo['values'] = (
            'wt-wt', 
            'br-pt (Brazil)', 
            'mx-es (Mexico)', 
            'ar-es (Argentina)', 
            'cl-es (Chile)', 
            'co-es (Colombia)', 
            'pe-es (Peru)', 
            've-es (Venezuela)',
            'es-es (Spain)',
            'us-en (USA)'
        )
        self.region_combo.grid(row=1, column=1, pady=5, sticky=tk.W)

        # Time Limit
        ttk.Label(self.main_frame, text="Time Limit:").grid(row=2, column=0, sticky=tk.W)
        self.time_var = tk.StringVar(value="Any")
        self.time_combo = ttk.Combobox(self.main_frame, textvariable=self.time_var, state="readonly")
        self.time_combo['values'] = ('Any', 'Day (d)', 'Week (w)', 'Month (m)', 'Year (y)')
        self.time_combo.grid(row=2, column=1, pady=5, sticky=tk.W)

        # Limit Results
        ttk.Label(self.main_frame, text="Max Results:").grid(row=3, column=0, sticky=tk.W)
        self.limit_entry = ttk.Entry(self.main_frame, width=10)
        self.limit_entry.insert(0, "20")
        self.limit_entry.grid(row=3, column=1, pady=5, sticky=tk.W)

        # Output File
        ttk.Label(self.main_frame, text="Output File:").grid(row=4, column=0, sticky=tk.W)
        self.output_entry = ttk.Entry(self.main_frame, width=40)
        self.output_entry.insert(0, "news_results.xlsx")
        self.output_entry.grid(row=4, column=1, pady=5, sticky=tk.W)
        self.browse_btn = ttk.Button(self.main_frame, text="Browse", command=self.browse_file)
        self.browse_btn.grid(row=4, column=2, padx=5)

        # Search Button
        self.search_btn = ttk.Button(self.main_frame, text="Search & Save", command=self.start_search)
        self.search_btn.grid(row=5, column=0, columnspan=3, pady=20)

        # Status Log
        self.log_text = tk.Text(self.main_frame, height=10, width=70, state=tk.DISABLED)
        self.log_text.grid(row=6, column=0, columnspan=3, pady=5)

    def log(self, message):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] {message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)

    def browse_file(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, filename)

    def get_time_code(self, label):
        mapping = {
            'Day (d)': 'd',
            'Week (w)': 'w',
            'Month (m)': 'm',
            'Year (y)': 'y',
            'Any': None
        }
        return mapping.get(label)

    def start_search(self):
        keywords = self.keywords_entry.get().split()
        if not keywords:
            messagebox.showwarning("Input Error", "Please enter at least one keyword.")
            return

        region = self.region_var.get()
        time_limit = self.get_time_code(self.time_var.get())
        try:
            limit = int(self.limit_entry.get())
        except ValueError:
            messagebox.showerror("Input Error", "Max results must be a number.")
            return
        
        output_file = self.output_entry.get()

        self.log(f"Starting search for: {keywords}")
        self.search_btn.config(state=tk.DISABLED)

        # Run in a separate thread to keep GUI responsive
        thread = threading.Thread(target=self.run_search, args=(keywords, limit, region, time_limit, output_file))
        thread.start()

    def run_search(self, keywords, limit, region, time_limit, output_file):
        # Extract just the code if label has description (e.g. "br-pt (Brazil)" -> "br-pt")
        region_code = region.split()[0]
        try:
            results = search_news(keywords, max_results=limit, region=region_code, timelimit=time_limit)
            if results:
                self.root.after(0, self.log, f"Found {len(results)} articles.")
                save_to_spreadsheet(results, output_file)
                self.root.after(0, self.log, f"Saved to {output_file}")
                self.root.after(0, messagebox.showinfo, "Success", f"Saved {len(results)} articles to:\n{output_file}")
            else:
                self.root.after(0, self.log, "No articles found.")
                self.root.after(0, messagebox.showinfo, "No Results", "No articles found matching criteria.")
        except Exception as e:
            self.root.after(0, self.log, f"Error: {str(e)}")
            self.root.after(0, messagebox.showerror, "Error", f"An error occurred:\n{str(e)}")
        finally:
            self.root.after(0, lambda: self.search_btn.config(state=tk.NORMAL))

if __name__ == "__main__":
    root = tk.Tk()
    app = NewsScraperApp(root)
    root.mainloop()
