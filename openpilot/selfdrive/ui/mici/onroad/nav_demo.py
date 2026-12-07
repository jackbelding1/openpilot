import raylib_nb as rl
from openpilot.common.filter_simple import BounceFilter
from openpilot.selfdrive.ui.mici.layouts.offroad_alerts import draw_card
from openpilot.selfdrive.ui.mici.widgets.button import PRESSED_SCALE
from openpilot.system.ui.lib.application import gui_app
from openpilot.system.ui.widgets import Widget

CARD_MARGIN = 10
CARD_SPACING = 15
CARD_HEIGHT = 220
ICON_COLOR = rl.Color(255, 255, 255, int(255 * 0.9))

# (icon, icon size, card width)
CARDS = [
  ("home", (55, 48), 170),
  ("work", (57, 48), 170),
  ("search", (48, 48), 84),
]


class DemoCard(Widget):
  def __init__(self, icon: str, icon_size: tuple[int, int], width: int):
    super().__init__()
    self.set_rect(rl.Rectangle(0, 0, width, CARD_HEIGHT))
    self._icon = gui_app.texture(f"icons_mici/nav_demo/{icon}.png", *icon_size)
    self._scale_filter = BounceFilter(1.0, 0.1, 1 / gui_app.target_fps)
    self._click_delay = 0.075

  def _render(self, _):
    scale = self._scale_filter.update(PRESSED_SCALE if self.is_pressed else 1.0)
    w, h = self._rect.width * scale, self._rect.height * scale
    cx, cy = self._rect.x + self._rect.width / 2, self._rect.y + self._rect.height / 2
    draw_card(rl.Rectangle(cx - w / 2, cy - h / 2, w, h), self.is_pressed)

    btn_y = cy - h / 2
    rl.draw_texture_ex(self._icon, rl.Vector2(cx - self._icon.width / 2, btn_y + (self._rect.height - self._icon.height) / 2), 0.0, 1.0, ICON_COLOR)


class NavDemoCards(Widget):
  def __init__(self):
    super().__init__()
    self._cards = [self._child(DemoCard(*card)) for card in CARDS]

  def set_touch_valid_callback(self, touch_callback):
    for card in self._cards:
      card.set_touch_valid_callback(touch_callback)

  def contains(self, pos: rl.Vector2) -> bool:
    return any(rl.check_collision_point_rec(pos, card.rect) for card in self._cards)

  def _render(self, rect: rl.Rectangle):
    x = rect.x + CARD_MARGIN
    for card in self._cards:
      card.set_position(x, rect.y + CARD_MARGIN)
      card.render()
      x += card.rect.width + CARD_SPACING
