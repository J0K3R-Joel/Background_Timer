import customtkinter as ctk
from util import Utility
from pathR import PathR

class Timing():
    DEFAULT_NAMES = {}
    DEFAULT_CONSTANTS = {}

    def __init__(self, master, TOP_LABEL_POS, top_label_content: ctk.CTkLabel, mode_site):
        self.master = master
        self.TOP_LABEL_POS = TOP_LABEL_POS
        self.top_label_content = top_label_content
        self.top_label_content.place(**self.TOP_LABEL_POS)
        self._mode_site = mode_site
        self.utility = Utility(master)
        self.path_man = PathR(self.__class__.__name__)


    def set_starting_colors(self):
        self.utility.update_colors()
        self.utility.draw_heading_line(scope=self.master)
        self.set_mode_button_colors()
        self.get_mode_site().configure(fg_color=self.utility.STANDARD_BACKGROUND_COLOR)
        self.master.configure(fg_color=self.utility.STANDARD_BACKGROUND_COLOR, bg_color=self.utility.STANDARD_BACKGROUND_COLOR)
        self.utility.draw_mode_line(self.get_mode_site())
        self.utility.draw_heading_line(scope=self.master)

    def build(self):
        pass

    def get_mode_site(self):
        return self._mode_site

    def set_mode_button_colors(self):
        widgets = self.utility.get_widgets_from_scope([], self._mode_site.winfo_children())
        for widget in widgets:
            if isinstance(widget, ctk.CTkButton):
                if not widget.cget('image'):
                    widget.configure(fg_color=self.utility.STANDARD_FG_COLOR, hover_color=self.utility.STANDARD_HOVER_COLOR)

    def set_top_label_content(self, label: ctk.CTkLabel):
        self.top_label_content = label

    def disable_mode_buttons(self):
        self.utility.disable_all_buttons_from_scope(self._mode_site)

    def enable_mode_buttons(self):
        self.utility.enable_all_buttons_from_scope(self._mode_site)