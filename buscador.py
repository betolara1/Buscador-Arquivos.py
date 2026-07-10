import os
import json
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

CONFIG_FILE = "config.json"

def load_config():
    """Carrega as configurações salvas, como a última pasta selecionada."""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return {"folder": "", "ext1": "dxf", "ext2": "promob", "analyze_all": False, "same_folder": False}

def save_config(config):
    """Salva as configurações no arquivo JSON."""
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4)
    except Exception as e:
        print(f"Erro ao salvar configurações: {e}")

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Buscador de Arquivos com Nomes Iguais - v1.2.0")
        self.geometry("850x600")
        
        # Cores e Estilo Moderno
        bg_color = "#f4f5f7"
        primary_color = "#0078D7"
        text_color = "#333333"
        
        self.configure(bg=bg_color)
        
        style = ttk.Style(self)
        style.theme_use('clam')
        
        # General configurations
        style.configure(".", background=bg_color, foreground=text_color, font=("Segoe UI", 10))
        style.configure("TFrame", background=bg_color)
        style.configure("TLabel", background=bg_color, foreground=text_color, font=("Segoe UI", 10))
        style.configure("TEntry", fieldbackground="white", borderwidth=0, padding=5)
        style.configure("TCheckbutton", background=bg_color, font=("Segoe UI", 10))
        
        # Treeview styling
        style.configure("Treeview", 
                        background="white",
                        foreground=text_color,
                        rowheight=32,
                        fieldbackground="white",
                        borderwidth=0,
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading", 
                        background="#e1e1e1", 
                        foreground=text_color, 
                        font=("Segoe UI", 10, "bold"),
                        borderwidth=0,
                        padding=8)
        style.map("Treeview.Heading", background=[('active', '#d1d1d1')])
        style.map("Treeview", background=[('selected', '#cce8ff')], foreground=[('selected', text_color)])
        
        self.config_data = load_config()
        
        # --- Seleção de Pasta ---
        frame_folder = ttk.Frame(self)
        frame_folder.pack(pady=(20, 10), padx=20, fill='x')
        
        ttk.Label(frame_folder, text="Pasta Alvo:", font=("Segoe UI", 10, "bold")).pack(side='left')
        self.entry_folder = ttk.Entry(frame_folder)
        self.entry_folder.pack(side='left', fill='x', expand=True, padx=10)
        self.entry_folder.insert(0, self.config_data.get("folder", ""))
        
        btn_browse = tk.Button(frame_folder, text="Procurar...", command=self.browse_folder,
                               bg="#e1e1e1", fg=text_color, font=("Segoe UI", 9), relief="flat", cursor="hand2", padx=10, pady=4)
        btn_browse.bind("<Enter>", lambda e: btn_browse.config(bg="#d1d1d1"))
        btn_browse.bind("<Leave>", lambda e: btn_browse.config(bg="#e1e1e1"))
        btn_browse.pack(side='right')
        
        # --- Extensões ---
        frame_exts = ttk.Frame(self)
        frame_exts.pack(pady=5, padx=20, fill='x')
        
        ttk.Label(frame_exts, text="Extensão 1:").grid(row=0, column=0, sticky='e')
        self.entry_ext1 = ttk.Entry(frame_exts, width=12)
        self.entry_ext1.grid(row=0, column=1, padx=5)
        self.entry_ext1.insert(0, self.config_data.get("ext1", "dxf"))
        
        ttk.Label(frame_exts, text="Extensão 2:").grid(row=0, column=2, sticky='e', padx=(20, 0))
        self.entry_ext2 = ttk.Entry(frame_exts, width=12)
        self.entry_ext2.grid(row=0, column=3, padx=5)
        self.entry_ext2.insert(0, self.config_data.get("ext2", "promob"))
        
        # --- Checkboxes de Opções ---
        self.analyze_all_var = tk.BooleanVar(value=self.config_data.get("analyze_all", False))
        self.chk_analyze_all = ttk.Checkbutton(frame_exts, text="Analisar Tudo", variable=self.analyze_all_var, command=self.toggle_extensions)
        self.chk_analyze_all.grid(row=0, column=4, padx=(20, 0))
        
        self.same_folder_var = tk.BooleanVar(value=self.config_data.get("same_folder", False))
        self.chk_same_folder = ttk.Checkbutton(frame_exts, text="Apenas na mesma pasta", variable=self.same_folder_var)
        self.chk_same_folder.grid(row=0, column=5, padx=(10, 0))
        
        self.toggle_extensions() # Configura o estado inicial dos campos
        
        # --- Botão de Busca ---
        self.btn_search = tk.Button(self, text="🔍 Buscar Arquivos", command=self.search_files, 
                               bg=primary_color, fg="white", activebackground="#005a9e", activeforeground="white",
                               font=("Segoe UI", 11, "bold"), relief="flat", cursor="hand2", padx=25, pady=8)
        self.btn_search.pack(pady=15)
        self.btn_search.bind("<Enter>", lambda e: self.btn_search.config(bg="#005a9e"))
        self.btn_search.bind("<Leave>", lambda e: self.btn_search.config(bg=primary_color))
        
        # --- Tabela de Resultados ---
        frame_results = ttk.Frame(self)
        frame_results.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        self.tree = ttk.Treeview(frame_results, columns=("Local", "Extensão", "Arquivo", "Ação"))
        self.tree.heading("#0", text="Nome Base")
        self.tree.heading("Local", text="Local do Arquivo")
        self.tree.heading("Extensão", text="Extensão")
        self.tree.heading("Arquivo", text="Nome com Extensão")
        self.tree.heading("Ação", text="Ação")
        
        self.tree.column("#0", width=160, anchor='w')
        self.tree.column("Local", width=300, anchor='w')
        self.tree.column("Extensão", width=90, anchor='center')
        self.tree.column("Arquivo", width=160, anchor='w')
        self.tree.column("Ação", width=90, anchor='center')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_results, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # --- Ações Rápidas (Excluir Tudo) ---
        frame_actions = ttk.Frame(self)
        frame_actions.pack(fill='x', padx=20, pady=(0, 20))
        
        ttk.Label(frame_actions, text="Excluir todos da extensão:").pack(side='left', padx=(0, 10))
        
        self.combo_delete_ext = ttk.Combobox(frame_actions, state="readonly", width=15, font=("Segoe UI", 10))
        self.combo_delete_ext.pack(side='left', padx=(0, 10))
        
        self.btn_delete_all = tk.Button(frame_actions, text="🗑 Excluir Tudo", command=self.delete_all_by_ext, 
                               bg="#d9534f", fg="white", activebackground="#c9302c", activeforeground="white",
                               font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2", padx=15, pady=4, state='disabled')
        self.btn_delete_all.pack(side='left')
        self.btn_delete_all.bind("<Enter>", lambda e: self.btn_delete_all.config(bg="#c9302c") if self.btn_delete_all['state'] != 'disabled' else None)
        self.btn_delete_all.bind("<Leave>", lambda e: self.btn_delete_all.config(bg="#d9534f") if self.btn_delete_all['state'] != 'disabled' else None)

        # Evento de clique na tabela
        self.tree.bind("<ButtonRelease-1>", self.on_tree_click)

    def browse_folder(self):
        folder = filedialog.askdirectory(initialdir=self.entry_folder.get())
        if folder:
            self.entry_folder.delete(0, tk.END)
            self.entry_folder.insert(0, folder)
            self._save_current_config()

    def toggle_extensions(self):
        if self.analyze_all_var.get():
            self.entry_ext1.config(state='disabled')
            self.entry_ext2.config(state='disabled')
        else:
            self.entry_ext1.config(state='normal')
            self.entry_ext2.config(state='normal')

    def _save_current_config(self):
        self.config_data["folder"] = self.entry_folder.get().strip()
        self.config_data["ext1"] = self.entry_ext1.get().strip()
        self.config_data["ext2"] = self.entry_ext2.get().strip()
        self.config_data["analyze_all"] = self.analyze_all_var.get()
        self.config_data["same_folder"] = self.same_folder_var.get()
        save_config(self.config_data)

    def delete_all_by_ext(self):
        ext_to_delete = self.combo_delete_ext.get()
        if not ext_to_delete:
            return
            
        if not messagebox.askyesno("Confirmar Exclusão em Massa", f"Tem certeza que deseja excluir TODOS os arquivos com a extensão '{ext_to_delete}' listados nos resultados?"):
            return
            
        deleted_count = 0
        error_count = 0
        
        for parent in self.tree.get_children():
            for child in self.tree.get_children(parent):
                values = list(self.tree.item(child, "values"))
                if values and values[3] == "🗑 Excluir" and values[1] == ext_to_delete:
                    filepath = os.path.join(values[0], str(values[2]))
                    try:
                        if os.path.exists(filepath):
                            os.remove(filepath)
                        values[3] = "Excluído"
                        self.tree.item(child, values=values)
                        deleted_count += 1
                    except Exception as e:
                        print(f"Erro ao excluir {filepath}: {e}")
                        error_count += 1
                        
        msg = f"{deleted_count} arquivos com extensão '{ext_to_delete}' foram excluídos."
        if error_count > 0:
            msg += f"\n{error_count} erros ao excluir."
        messagebox.showinfo("Resultado da Exclusão", msg)

    def on_tree_click(self, event):
        region = self.tree.identify("region", event.x, event.y)
        if region == "cell":
            column = self.tree.identify_column(event.x)
            row = self.tree.identify_row(event.y)
            
            # #4 = Ação (coluna #0 é a raiz, então Local=#1, Extensão=#2, Arquivo=#3, Ação=#4)
            if column == "#4":
                item = self.tree.item(row)
                values = item.get("values", [])
                
                # Ignora clique se for na linha "pai" (Nome Base)
                if not values: return
                
                values = list(values)
                if values[3] != "🗑 Excluir": return  # Já foi excluído
                
                # values: 0=Local, 1=Extensão, 2=Arquivo, 3=Ação
                filepath = os.path.join(values[0], str(values[2]))
                    
                if messagebox.askyesno("Confirmar Exclusão", f"Tem certeza que deseja excluir permanentemente o arquivo abaixo?\n\n{filepath}"):
                    try:
                        if os.path.exists(filepath):
                            os.remove(filepath)
                        messagebox.showinfo("Sucesso", "Arquivo excluído com sucesso!")
                        
                        # Atualizar a linha para mostrar que foi excluído
                        values[3] = "Excluído"
                        self.tree.item(row, values=values)
                    except Exception as e:
                        messagebox.showerror("Erro", f"Erro ao excluir arquivo:\n{e}")

    def search_files(self):
        folder = self.entry_folder.get().strip()
        analyze_all = self.analyze_all_var.get()
        same_folder_only = self.same_folder_var.get()
        ext1 = self.entry_ext1.get().strip()
        ext2 = self.entry_ext2.get().strip()
        
        if not folder or not os.path.isdir(folder):
            messagebox.showerror("Erro", "Por favor, selecione uma pasta válida.")
            return
            
        if not analyze_all and not ext1 and not ext2:
            messagebox.showerror("Erro", "Por favor, preencha pelo menos uma extensão ou marque 'Analisar Tudo'.")
            return
            
        if not analyze_all:
            ext1 = ext1.lstrip('.').lower()
            ext2 = ext2.lstrip('.').lower()
        
        # Salva o estado atual para a próxima vez
        self._save_current_config()
        
        # Limpar resultados anteriores
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        self.combo_delete_ext.set('')
        self.combo_delete_ext['values'] = []
        self.btn_delete_all.config(state='disabled')
            
        results_found = 0
        base_names = {}
        
        # Percorrer diretórios e subdiretórios
        for root, dirs, files in os.walk(folder):
            for f in files:
                name, ext = os.path.splitext(f)
                ext = ext.lstrip('.').lower()
                
                if not analyze_all and ext not in (ext1, ext2):
                    continue
                    
                rel_path = os.path.relpath(root, folder)
                display_path = folder if rel_path == '.' else os.path.join(folder, rel_path)
                
                name_lower = name.lower()
                key = (display_path, name_lower) if same_folder_only else name_lower
                
                if key not in base_names:
                    base_names[key] = {}
                
                if ext not in base_names[key]:
                    base_names[key][ext] = []
                
                base_names[key][ext].append({"filename": f, "path": display_path})
        
        found_extensions = set()

        # Verificar e popular a tabela
        for key, exts_dict in base_names.items():
            name = key[1] if same_folder_only else key
            display_path_key = key[0] if same_folder_only else None
            
            total_files = sum(len(file_list) for file_list in exts_dict.values())
            
            match_found = False
            if analyze_all:
                if total_files > 1:
                    match_found = True
            else:
                if ext1 and not ext2:
                    match_found = (ext1 in exts_dict)
                elif ext2 and not ext1:
                    match_found = (ext2 in exts_dict)
                elif ext1 == ext2:
                    match_found = (ext1 in exts_dict and len(exts_dict[ext1]) > 1)
                else:
                    match_found = (ext1 in exts_dict and ext2 in exts_dict)
                    
            if match_found:
                parent_text = f"{name} ({display_path_key})" if same_folder_only else name
                parent = self.tree.insert("", "end", text=parent_text, open=False)
                
                all_files = []
                if analyze_all:
                    for e in exts_dict:
                        all_files.extend(exts_dict[e])
                else:
                    if ext1 in exts_dict:
                        all_files.extend(exts_dict[ext1])
                    if ext2 and ext2 != ext1 and ext2 in exts_dict:
                        all_files.extend(exts_dict[ext2])
                    
                for f_info in all_files:
                    filename = f_info["filename"]
                    ext = os.path.splitext(filename)[1].lstrip('.').lower()
                    
                    self.tree.insert(parent, "end", values=(
                        f_info["path"], 
                        ext,
                        filename, 
                        "🗑 Excluir"
                    ))
                    results_found += 1
                    found_extensions.add(ext)
                    
        if results_found > 0:
            found_extensions = list(found_extensions)
            found_extensions.sort()
            self.combo_delete_ext['values'] = found_extensions
            self.combo_delete_ext.current(0)
            self.btn_delete_all.config(state='normal')
            
        if results_found == 0:
            if analyze_all:
                messagebox.showinfo("Resultado da Busca", "Nenhum arquivo com nome repetido foi encontrado.")
            else:
                if ext1 and ext2 and ext1 != ext2:
                    messagebox.showinfo("Resultado da Busca", f"Nenhum arquivo com os formatos ({ext1} e {ext2}) foi encontrado para o mesmo nome.")
                else:
                    ext_buscada = ext1 if ext1 else ext2
                    messagebox.showinfo("Resultado da Busca", f"Nenhum arquivo com formato '{ext_buscada}' foi encontrado.")

if __name__ == "__main__":
    app = App()
    app.mainloop()
