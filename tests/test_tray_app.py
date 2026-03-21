import unittest

from admitad_tray.tray_app import TrayApp, TrayVisualState, make_visible


class DummyIcon:
    def __init__(self) -> None:
        self.visible = False


class TrayAppTests(unittest.TestCase):
    def test_make_visible_marks_icon_visible(self) -> None:
        icon = DummyIcon()

        make_visible(icon)

        self.assertTrue(icon.visible)

    def test_render_icon_uses_transparent_background(self) -> None:
        app = TrayApp("https://example.com", lambda: None, lambda: None)
        state = TrayVisualState(balance_text="860", tooltip="test", alert=False)

        image = app._render_icon(state)

        self.assertEqual(image.getpixel((0, 0))[3], 0)
        self.assertTrue(
            any(image.getpixel((x, y))[3] > 0 for x in range(image.width) for y in range(image.height))
        )


if __name__ == '__main__':
    unittest.main()
