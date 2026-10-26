import tkinter as tk
from tkinter import simpledialog


class BrocoliDialog(simpledialog.Dialog, object):
    def buttonbox(self):
        # tweak to allow body expansion inside the simpledialog
        self.initial_focus.master.pack(
            padx=5, pady=5, expand=True, fill=tk.BOTH, side=tk.TOP
        )
        self.initial_focus.master.columnconfigure(1, weight=1)

        super(BrocoliDialog, self).buttonbox()
