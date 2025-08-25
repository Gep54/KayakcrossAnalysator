import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd

# Import your analysis and Excel handler modules
import AnalysisFce as af    # analyse_position function
import excelDBhandler as edh  # filter_races function

class RaceAnalysisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Race Analysis Tool")
        self.df = None
        self.filtered_df = None

        # Load Excel button
        tk.Button(root, text="Load Excel Sheet", command=self.load_excel).grid(row=0, column=0, padx=10, pady=5)

        # Filter labels and entries
        tk.Label(root, text="RaceID:").grid(row=1, column=0, sticky='e')
        self.race_entry = tk.Entry(root)
        self.race_entry.grid(row=1, column=1)

        tk.Label(root, text="HeatID:").grid(row=2, column=0, sticky='e')
        self.heat_entry = tk.Entry(root)
        self.heat_entry.grid(row=2, column=1)

        tk.Label(root, text="GateID:").grid(row=3, column=0, sticky='e')
        self.gate_entry = tk.Entry(root)
        self.gate_entry.grid(row=3, column=1)

        # Racer selection
        tk.Label(root, text="Racer to Analyse:").grid(row=4, column=0, sticky='e')
        self.racer_var = tk.StringVar(value="2")
        tk.OptionMenu(root, self.racer_var, "2", "3", "4").grid(row=4, column=1)

        # Analyse button
        tk.Button(root, text="Analyse", command=self.analyse).grid(row=5, column=0, columnspan=2, pady=10)

        # Show filtered DataFrame button
        tk.Button(root, text="Show Filtered DataFrame", command=self.show_filtered_df).grid(row=6, column=0, columnspan=2)

        # Output box for analysis
        self.output_text = tk.Text(root, height=12, width=80)
        self.output_text.grid(row=7, column=0, columnspan=2, padx=10, pady=5)

        # Treeview for filtered DataFrame
        self.tree_frame = tk.Frame(root)
        self.tree_frame.grid(row=8, column=0, columnspan=2, padx=10, pady=5)
        self.tree = None  # will initialize when showing filtered df

    def load_excel(self):
        file_path = filedialog.askopenfilename(filetypes=[("Excel Files", "*.xlsx *.xls")])
        if file_path:
            try:
                # Use your excelDBhandler function to load sheet as DataFrame
                self.df = edh.load_excel_sheet(file_path)
                messagebox.showinfo("Success", "Excel sheet loaded successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load Excel file:\n{e}")

    def filter_dataframe(self):
        if self.df is None:
            return None

        race_id = self.parse_entry(self.race_entry.get())
        heat_id = self.parse_entry(self.heat_entry.get())
        gate_id = self.parse_entry(self.gate_entry.get())

        # Use your excelDBhandler filter_races function
        self.filtered_df = edh.filter_races(self.df, race_id, heat_id, gate_id)
        return self.filtered_df

    def analyse(self):
        filtered_df = self.filter_dataframe()
        if filtered_df is None or filtered_df.empty:
            messagebox.showwarning("No Data", "No data available for analysis with the selected filters.")
            return

        racer = int(self.racer_var.get())
        results = af.analyse_position(filtered_df, racer)

        # Display results
        self.output_text.delete('1.0', tk.END)
        for choice, data in results.items():
            self.output_text.insert(tk.END, f"{choice}: played {data['total']}x | "
                                            f"contention {data['contention']} | first {data['firstplace']}\n")

    def show_filtered_df(self):
        filtered_df = self.filter_dataframe()
        if filtered_df is None or filtered_df.empty:
            messagebox.showinfo("Info", "No data to display with current filters.")
            return

        # Destroy previous tree if exists
        if self.tree:
            self.tree.destroy()

        self.tree = ttk.Treeview(self.tree_frame)
        self.tree.pack(fill='both', expand=True)

        # Define columns
        self.tree["columns"] = list(filtered_df.columns)
        self.tree["show"] = "headings"

        for col in filtered_df.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=80, anchor='center')

        # Insert data
        for _, row in filtered_df.iterrows():
            self.tree.insert("", "end", values=list(row))

    def parse_entry(self, val):
        if val != "":
            return str(val)
        else:
            return None


if __name__ == "__main__":
    root = tk.Tk()
    app = RaceAnalysisGUI(root)
    root.mainloop()
