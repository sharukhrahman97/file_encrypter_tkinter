from tkinter import (
    filedialog,
    END,
)
from tkinterdnd2 import DND_FILES, TkinterDnD
import customtkinter as ctk
from customtkinter import CTkLabel, CTkTabview, CTkEntry, CTkButton, CTkFont
import os
from CTkListbox import CTkListbox
from CTkMessagebox import CTkMessagebox
from handlers import encrypt, decrypt, FileNameDatabase


# ctk.set_appearance_mode("Dark")
# #"blue", "green", "dark-blue", "sweetkind"
# ctk.set_default_color_theme("sweetkind")


class Tk(ctk.CTk, TkinterDnD.DnDWrapper):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.TkdndVersion = TkinterDnD._require(self)


class EncryptInputs:
    file_path = None
    password = None


class DecryptInputs:
    file_path = None
    password = None


def encrypt_file_picker(master):

    def drop(event):
        if os.path.exists(event.data):
            entry.delete(0, END)
            # entry_sv.set(event.data)
            EncryptInputs.file_path = event.data
            entry.insert(END, event.data)
        else:
            CTkMessagebox(master, title="Error", message="Error has occurred")

    def open_file_dialog():
        entry.delete(0, END)
        filename = filedialog.askopenfilename()
        EncryptInputs.file_path = filename
        entry.insert(END, filename)

    label = CTkLabel(
        master,
        text="Pick the file to Encrypt",
        font=CTkFont(family="Arial", size=16, weight="bold"),
    )
    label.grid(row=1, column=0, pady=(20, 5), sticky="W", columnspan=2, padx=10)

    entry = CTkEntry(master, width=200, height=30)
    entry.grid(row=2, column=0, sticky="W", padx=(10, 2.5))
    entry.bind(
        "<KeyRelease>",
        lambda event: setattr(EncryptInputs, "file_path", entry.get()),
    )
    entry.drop_target_register(DND_FILES)
    entry.dnd_bind("<<Drop>>", drop)
    button = CTkButton(
        master,
        text="📁",
        font=CTkFont(family="Arial", size=16),
        width=30,
        height=30,
        command=open_file_dialog,
    )
    button.grid(row=2, column=1, sticky="W", padx=(2.5, 10))


def encrypt_password_box(master):
    label = CTkLabel(
        master,
        text="Enter your password",
        font=CTkFont(family="Arial", size=16, weight="bold"),
    )
    label.grid(row=3, column=0, pady=(20, 5), sticky="W", columnspan=2, padx=10)

    password = CTkEntry(master, height=30, width=250, show="*")
    password.grid(row=4, column=0, padx=10, columnspan=2)
    password.bind(
        "<KeyRelease>",
        lambda event: setattr(EncryptInputs, "password", password.get()),
    )


def encrypt_file(master,update_listbox):
    if EncryptInputs.file_path and EncryptInputs.password:
        try:
            encrypt(EncryptInputs.file_path, EncryptInputs.password)
            update_listbox()
            CTkMessagebox(
                master, title="Success", message="File encrypted successfully!"
            )
        except Exception as e:
            CTkMessagebox(master, title="Error", message=str(e))
    else:
        CTkMessagebox(master, title="Error", message="Fill everything!")


def encrypt_button(master,update_listbox):
    button = CTkButton(
        master,
        text="Begin Encrypt",
        font=CTkFont(family="Arial", size=16, weight="bold"),
        width=250,
        height=30,
        command=lambda: encrypt_file(master,update_listbox),
    )
    button.grid(row=5, column=0, padx=10, columnspan=2, pady=(20, 20))


def decrypt_file_picker(master):
    fb = FileNameDatabase()
    label = CTkLabel(
        master,
        text="Youtube video tags",
        font=CTkFont(family="Arial", size=16, weight="bold"),
    )
    label.grid(row=1, column=0, pady=(20, 5), sticky="W", padx=10)

    listbox = CTkListbox(master, width=250, height=320)

    def update_listbox():
        listbox.delete(0, "end")  # Clear current items in listbox
        list_items = fb.list_files()  # Get updated list from database
        for index, option in enumerate(list_items):
            listbox.insert(index, option)  # Insert updated items into listbox

    listbox.grid(row=2, column=0)

    def select_item(event):
        selected = listbox.curselection()
        if selected != None:
            DecryptInputs.file_path = listbox.get(selected)

    listbox.configure(command=select_item)
    update_listbox()
    return update_listbox


def decrypt_password_box(master):
    label = CTkLabel(
        master,
        text="Enter your password",
        font=CTkFont(family="Arial", size=16, weight="bold"),
    )
    label.grid(row=3, column=0, pady=(20, 5), sticky="W", columnspan=2, padx=10)

    password = CTkEntry(master, height=30, width=250, show="*")
    password.grid(row=4, column=0, padx=10, columnspan=2)
    password.bind(
        "<KeyRelease>",
        lambda event: setattr(DecryptInputs, "password", password.get()),
    )


def decrypt_file(master, update_listbox):
    if DecryptInputs.file_path and DecryptInputs.password:
        try:
            decrypt(DecryptInputs.file_path, DecryptInputs.password)
            update_listbox()
            CTkMessagebox(
                master, title="Success", message="File decrypted successfully!"
            )
        except Exception as e:
            CTkMessagebox(master, title="Error", message="Incorrect Password")
    else:
        CTkMessagebox(master, title="Error", message="Fill everything!")


def decrypt_button(master, update_listbox):
    button = CTkButton(
        master,
        text="Begin Decrypt",
        font=CTkFont(family="Arial", size=16, weight="bold"),
        width=250,
        height=30,
        command=lambda: decrypt_file(master, update_listbox),
    )
    button.grid(row=5, column=0, padx=10, columnspan=2, pady=(20, 20))


def tab_bar(tk: Tk):
    custom_font = CTkFont("Poppins", 16, "bold")
    tabview = CTkTabview(tk, width=270)
    tabview.grid(padx=10, pady=10)
    tabview._segmented_button.grid(row=0, column=0, sticky="W")
    tabview._segmented_button.configure(corner_radius=10, font=custom_font)
    tabview.add("Encrypt")  # add tab at the end
    tabview.add("Decrypt")  # add tab at the end

    encrypt_master = tabview.tab("Encrypt")
    decrypt_master = tabview.tab("Decrypt")

    encrypt_file_picker(encrypt_master)
    encrypt_password_box(encrypt_master)

    update_listbox = decrypt_file_picker(decrypt_master)
    decrypt_password_box(decrypt_master)
    encrypt_button(encrypt_master, update_listbox)
    decrypt_button(decrypt_master, update_listbox)


def render(tk: Tk):
    tk.title("File locker")
    tab_bar(tk)


if __name__ == "__main__":
    if not os.path.exists("encrypted_files/"):
        os.makedirs("encrypted_files/")
    if not os.path.exists("decrypted_files/"):
        os.makedirs("decrypted_files/")
    tk = Tk()
    tk.columnconfigure(0, weight=1)
    render(tk)
    tk.mainloop()
