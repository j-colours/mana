#!/usr/bin/env python3

# Author: jcolours
# Date: 2026-05-27

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Button, Label


class Mana(App):
    CSS = """
    Screen { align: center middle; }
    Label  { margin: 1 0; }
    """

    def compose(self) -> ComposeResult:
        yield Header()
        yield Label("Hello from Textual!", id="msg")
        yield Button("Click me", id="btn")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.query_one("#msg", Label).update("Button was pressed!")


Mana().run()
