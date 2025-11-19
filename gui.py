import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Initialize app window
root = tk.Tk()
root.title("🌍 Multilingual Language Translator")
root.geometry("550x500")
root.resizable(False, False)
root.configure(bg="#000000")  # Black background

# Fetch supported languages
lang_dict = GoogleTranslator(source='auto', target='en').get_supported_languages(as_dict=True)
languages = lang_dict  # keys: 'english', 'hindi', ... values: 'en', 'hi'
language_names = list(languages.keys())  # all lowercase

# Translation function
def translate_text():
    input_txt = input_text.get("1.0", tk.END).strip()
    
    if not input_txt:
        messagebox.showwarning("Input Required", "Please enter some text.")
        return

    try:
        src = languages[source_lang.get().strip().lower()]
        tgt = languages[target_lang.get().strip().lower()]

        translated = GoogleTranslator(source=src, target=tgt).translate(input_txt)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Translation Error", str(e))

# Style
style = ttk.Style()
style.theme_use("default")
style.configure("TCombobox", fieldbackground="white", background="white")

# Dropdowns and widgets
tk.Label(root, text="Select Source Language:", font=('Arial', 11), bg="black", fg="white").pack(pady=5)
source_lang = ttk.Combobox(root, values=language_names, width=50, state="readonly")
source_lang.set("english")
source_lang.pack()

tk.Label(root, text="Select Target Language:", font=('Arial', 11), bg="black", fg="white").pack(pady=5)
target_lang = ttk.Combobox(root, values=language_names, width=50, state="readonly")
target_lang.set("hindi")
target_lang.pack()

tk.Label(root, text="Enter Text:", font=('Arial', 11), bg="black", fg="white").pack(pady=5)
input_text = tk.Text(root, height=6, width=60, bg="#1c1c1c", fg="white", insertbackground='white')
input_text.pack(pady=5)

# Translate button
def on_enter(e):
    translate_btn.config(bg="#003366")  # dark blue

def on_leave(e):
    translate_btn.config(bg="#007BFF")  # blue

translate_btn = tk.Button(
    root, text="Translate", command=translate_text,
    bg="#007BFF", fg="white", font=('Arial', 12), relief="flat", padx=10, pady=5
)
translate_btn.bind("<Enter>", on_enter)
translate_btn.bind("<Leave>", on_leave)
translate_btn.pack(pady=10)

tk.Label(root, text="Translated Text:", font=('Arial', 11), bg="black", fg="white").pack()
output_text = tk.Text(root, height=6, width=60, bg="#1c1c1c", fg="white", insertbackground='white')
output_text.pack(pady=5)

# Run the app
root.mainloop()
