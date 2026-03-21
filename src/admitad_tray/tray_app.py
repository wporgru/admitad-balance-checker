from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable
import webbrowser

from .formatting import format_tooltip, format_tray_balance

try:
    import pystray
    from PIL import Image, ImageDraw, ImageFont
except Exception:  # pragma: no cover
    pystray = None
    Image = None
    ImageDraw = None
    ImageFont = None


def make_visible(icon) -> None:
    icon.visible = True


@dataclass
class TrayVisualState:
    balance_text: str
    tooltip: str
    alert: bool


class TrayApp:
    def __init__(self, open_url: str, on_refresh: Callable[[], None], on_quit: Callable[[], None]) -> None:
        self.open_url = open_url
        self.on_refresh = on_refresh
        self.on_quit = on_quit
        self.icon = None

    def create_visual_state(self, snapshot, alert: bool) -> TrayVisualState:
        return TrayVisualState(
            balance_text=format_tray_balance(snapshot.balance),
            tooltip=format_tooltip(snapshot),
            alert=alert,
        )

    def _render_icon(self, state: TrayVisualState):
        size = 64
        image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        fill = (255, 255, 255, 255)
        font = self._load_font(state.balance_text)
        bbox = draw.textbbox((0, 0), state.balance_text, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        draw.text(((size - w) / 2, (size - h) / 2 - 6), state.balance_text, fill=fill, font=font)
        return image

    def _load_font(self, text: str):
        font_candidates = [
            Path(r"C:\Windows\Fonts\segoeuib.ttf"),
            Path(r"C:\Windows\Fonts\arialbd.ttf"),
        ]
        for size in (38, 34, 30, 26, 22):
            for candidate in font_candidates:
                if candidate.exists():
                    font = ImageFont.truetype(str(candidate), size=size)
                    bbox = font.getbbox(text)
                    width = bbox[2] - bbox[0]
                    if width <= 60:
                        return font
        return ImageFont.load_default()

    def run(self, initial_state: TrayVisualState) -> None:
        if pystray is None:
            raise RuntimeError("pystray and Pillow are required to run the tray app")

        def on_open(icon, item):
            webbrowser.open(self.open_url)

        menu = pystray.Menu(
            pystray.MenuItem("Открыть Admitad", on_open, default=True),
            pystray.MenuItem("Обновить сейчас", lambda icon, item: self.on_refresh()),
            pystray.MenuItem("Выход", lambda icon, item: self.on_quit()),
        )
        self.icon = pystray.Icon("AdmitadTray", self._render_icon(initial_state), initial_state.tooltip, menu)
        self.icon.run(make_visible)

    def update(self, state: TrayVisualState) -> None:
        if self.icon is None:
            return
        self.icon.icon = self._render_icon(state)
        self.icon.title = state.tooltip

    def stop(self) -> None:
        if self.icon is not None:
            self.icon.stop()
