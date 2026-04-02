import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter.filedialog import asksaveasfilename

# --- Theme Colors (Space Nebula Palette) ---
BG_MAIN = "#0b0e14"       # Deep Space Black
BG_ACCENT = "#161b22"     # Dark Galaxy Grey
TEXT_PRIMARY = "#e6edf3"  # Starlight White
ACCENT_COLOR = "#bd93f9"  # Nebula Purple
STAR_GOLD = "#f1fa8c"    # Glowing Star Yellow
SUCCESS_COLOR = "#50fa7b" # Alien Green

def do_command(command):
    url_val = url_entry.get().strip()
    if not url_val:
        url_val = "127.0.0.1"
    
    command_textbox.config(state=tk.NORMAL)
    command_textbox.delete(1.0, tk.END)
    
    # Adding decorative stars to the output
    command_textbox.insert(tk.END, f"✨ MISSION START: {command.upper()} ✨\n", "star_text")
    command_textbox.insert(tk.END, f"🔭 Scanning coordinates: {url_val}\n", "status")
    command_textbox.insert(tk.END, "─" * 50 + "\n", "separator")
    command_textbox.update()

    with subprocess.Popen(f"{command} {url_val}", stdout=subprocess.PIPE, 
                          stderr=subprocess.STDOUT, bufsize=1, 
                          universal_newlines=True, shell=True) as p:
        for line in p.stdout:
            # Add a small star prefix to each line of data
            command_textbox.insert(tk.END, f"  ★ {line}")
            command_textbox.see(tk.END)
            command_textbox.update()
    
    command_textbox.insert(tk.END, "\n✨ MISSION COMPLETE. DATA RETRIEVED. ✨", "star_text")
    command_textbox.config(state=tk.DISABLED)

def mSave():
    filename = asksaveasfilename(defaultextension='.txt',
                                filetypes=(('Text files', '*.txt'), ('All files', '*.*')))
    if filename:
        with open(filename, mode='w', encoding='utf-8') as file:
            file.write(command_textbox.get("1.0", tk.END))

# --- GUI Setup ---
root = tk.Tk()
root.title("Nebula Network Terminal")
root.geometry("750x600")
root.configure(bg=BG_MAIN)

container = tk.Frame(root, bg=BG_MAIN, padx=30, pady=20)
container.pack(expand=True, fill="both")

# 1. Starry Header
header_label = tk.Label(container, text="★ NEBULA DIAGNOSTICS ★", 
                        font=("Fixedsys", 20, "bold"), fg=STAR_GOLD, bg=BG_MAIN)
header_label.pack(pady=(0, 15))

# 2. Input Area
frame_URL = tk.Frame(container, bg=BG_MAIN)
frame_URL.pack(fill="x", pady=5)

url_entry = tk.Entry(frame_URL, font=("Consolas", 14), bg=BG_ACCENT, 
                     fg=SUCCESS_COLOR, insertbackground="white", 
                     relief="flat", borderwidth=8)
url_entry.pack(side=tk.LEFT, expand=True, fill="x")
url_entry.insert(0, "www.pltw.org")

# 3. Output Window
command_textbox = tksc.ScrolledText(container, height=15, bg=BG_ACCENT, 
                                    fg=TEXT_PRIMARY, font=("Consolas", 11),
                                    relief="flat", padx=15, pady=15)
command_textbox.pack(expand=True, fill="both", pady=20)

# Initial "Starfield" filler
command_textbox.insert(tk.END, " .      * .           .   * .\n  * Ready for Launch...    .        *\n .   * .         * .     .", "star_text")

# Styling Tags
command_textbox.tag_config("star_text", foreground=STAR_GOLD, justify='center', font=("Consolas", 12, "italic"))
command_textbox.tag_config("status", foreground=ACCENT_COLOR)
command_textbox.tag_config("separator", foreground="#44475a")

# 4. Buttons
frame_btns = tk.Frame(container, bg=BG_MAIN)
frame_btns.pack(fill="x")

def create_btn(parent, text, cmd, color):
    return tk.Button(parent, text=text, command=cmd, font=("Arial", 10, "bold"),
                     bg=color, fg=BG_MAIN, activebackground=STAR_GOLD,
                     relief="flat", padx=25, pady=10, cursor="heart")

# Buttons with star symbols
btn_ping = create_btn(frame_btns, "★ RUN PING", lambda: do_command("ping"), ACCENT_COLOR)
btn_ping.pack(side=tk.LEFT, padx=5)

btn_whois = create_btn(frame_btns, "★ WHOIS", lambda: do_command("whois"), "#8be9fd")
btn_whois.pack(side=tk.LEFT, padx=5)

btn_save = create_btn(frame_btns, "💾 SAVE LOG", mSave, SUCCESS_COLOR)
btn_save.pack(side=tk.RIGHT, padx=5)

root.mainloop()