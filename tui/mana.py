#!/usr/bin/env python3

# Author: jcolours
# Date: 2026-05-27

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Button, Label
from textual.containers import Horizontal, Vertical


class ManaApp(App):
    CSS_PATH = "mana.tcss"

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal():
            with Vertical(id="left_sidebar"):
                yield Label("Left Sidebar")
            with Vertical(id="main"):
                yield Label("Main Area")
            with Vertical(id="right_sidebar"):
                yield Label("Right Sidebar")
        yield Footer()


if __name__ == "__main__":
    ManaApp().run()
