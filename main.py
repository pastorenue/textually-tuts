import logging

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer
from components.stopwatch import Stopwatch
from textual.containers import VerticalScroll
from textual.logging import TextualHandler


logging.basicConfig(
    level=logging.NOTSET,
    handlers=[TextualHandler()],
    format="%(asctime)s %(levelname)s %(message)s",
)

log = logging.getLogger("textual.app")

class StopWatchApp(App):
    """A simple textual app that displays a stopwatch."""
    BINDINGS = [
        ("t", "toggle_dark", "Toggle Theme"),
        ("a", "add_stopwatch", "Add"),
        ("r", "remove_stopwatch", "Remove"),
        ("q", "quit", "Quit the app"),
    ]
    CSS_PATH = "styles/app.tcss"

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        log.info("Composing the main app layout.")
        yield Header()
        yield Footer()
        yield VerticalScroll(Stopwatch(), id="timers")
    
    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )
    
    def action_add_stopwatch(self) -> None:
        """An action to add a new stopwatch."""
        stop_watch = Stopwatch()
        self.query_one("#timers").mount(stop_watch)
        stop_watch.scroll_visible()
    
    def action_remove_stopwatch(self) -> None:
        """An action to remove the last stopwatch."""
        stop_watch = self.query("Stopwatch")
        if stop_watch:
            stop_watch.last().remove()


if __name__ == "__main__":
    app = StopWatchApp()
    app.run()
