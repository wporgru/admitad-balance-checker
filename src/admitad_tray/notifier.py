from __future__ import annotations

try:
    from winotify import Notification, audio
except Exception:  # pragma: no cover
    Notification = None
    audio = None


class WindowsNotifier:
    def notify(self, title: str, message: str) -> None:
        if Notification is None:
            return
        toast = Notification(app_id="Admitad Tray", title=title, msg=message)
        if audio is not None:
            toast.set_audio(audio.Default, loop=False)
        toast.show()
