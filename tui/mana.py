#!/usr/bin/env python3

# Author: jcolours
# Date: 2026-05-27

from textual import events
from textual.app import App, ComposeResult
from textual.color import Color
from textual.widgets import Header, Footer, Label, RichLog, Input, Button, DirectoryTree
from textual.containers import Horizontal, Vertical
import subprocess
import pathlib


class ManaApp(App):
    # Settings
    TITLE = "Mana"
    SUB_TITLE = "v1.0"
    BINDINGS = [("q", "quit", "Quit"), ("d", "toggle_dark", "Toggle Dark Mode")]
    CSS_PATH = "mana.tcss"

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal():
            with Vertical(id="left_sidebar"):
                yield Label("Left Sidebar")
            with Vertical(id="main"):
                yield Input(placeholder="File Name", id="file")
                yield Input(placeholder="Destination", id="dest")
                yield Button("Move", id="move_btn")
                yield DirectoryTree("./")
            with Vertical(id="right_sidebar"):
                yield Label("Right Sidebar")
        yield Footer()

    def action_toggle_dark(self) -> None:
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

    def key_space(self) -> None:
        self.notify("User pressed the space bar")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "move_btn":
            self.run_move()

    def run_move(self) -> None:
        file = self.query_one("#file", Input).value
        dest = self.query_one("#dest", Input).value

        result = subprocess.run(
            ["mana", "-s", file, dest], capture_output=True, text=True
        )

        self.notify(f"{result}")

    def build_filesystem(self) -> None:
        pass


if __name__ == "__main__":
    app = ManaApp()
    app.run()
