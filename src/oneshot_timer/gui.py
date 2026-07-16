import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFrame, QGraphicsDropShadowEffect
from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtGui import QFont, QScreen, QColor

from .timer_logic import CountdownTimer
from .actions import on_countdown_finished

SIZES = {
    "nano": {"window": (100, 45), "time_font": 14, "btn_font": 8, "btn_pad": "2px 4px"},
    "tiny": {"window": (140, 60), "time_font": 18, "btn_font": 10, "btn_pad": "4px 8px"},
    "small": {"window": (200, 90), "time_font": 28, "btn_font": 12, "btn_pad": "6px 12px"},
    "standard": {"window": (250, 150), "time_font": 48, "btn_font": 14, "btn_pad": "8px 16px"},
    "large": {"window": (400, 250), "time_font": 72, "btn_font": 20, "btn_pad": "12px 24px"},
    "jumbo": {"window": (600, 400), "time_font": 120, "btn_font": 32, "btn_pad": "20px 40px"},
}

class CountdownApp(QWidget):
    def __init__(self, args):
        super().__init__()
        
        self.args = args
        self.total_seconds = args.time
        self.extend_seconds = args.extend
        self.size_profile = SIZES.get(args.size, SIZES["standard"])
        
        self.timer_logic = CountdownTimer(self.total_seconds)
        self._drag_pos = None
        
        self.init_ui()
        
        # Setup QTimer for 1-second ticks
        self.qtimer = QTimer(self)
        self.qtimer.timeout.connect(self.update_timer)
        self.timer_logic.running = True
        self.qtimer.start(1000)

    def init_ui(self):
        # Configure window: Keep on top, frameless (no close button/decorations)
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.FramelessWindowHint | Qt.WindowType.Tool)
        # Required for drop shadow to be visible outside the central frame
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowTitle("Countdown")
        
        # We need a margin so the shadow isn't clipped by the translucent window bounds
        margin = 15
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(margin, margin, margin, margin)
        
        self.container = QFrame(self)
        self.container.setObjectName("Container")
        
        # Drop shadow effect
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 120))
        self.container.setGraphicsEffect(shadow)
        
        # Inner layout for the container
        layout = QVBoxLayout(self.container)
        
        # Adjust margins based on size profile
        if self.args.size in ["nano", "tiny"]:
            layout.setContentsMargins(5, 5, 5, 5)
            layout.setSpacing(2)
        elif self.args.size == "small":
            layout.setContentsMargins(8, 8, 8, 8)
            layout.setSpacing(5)
        else:
            layout.setContentsMargins(15, 15, 15, 15)
            
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Time display label
        self.time_label = QLabel(self.timer_logic.format_time())
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font = QFont("Monospace", self.size_profile["time_font"], QFont.Weight.Bold)
        font.setStyleHint(QFont.StyleHint.Monospace)
        self.time_label.setFont(font)
        layout.addWidget(self.time_label)
        
        # Extend button
        human_extend = CountdownTimer.format_human(self.extend_seconds)
        self.extend_btn = QPushButton(f"+{human_extend}")
        if self.args.size not in ["nano", "tiny"]:
            self.extend_btn.setText(f"Extend (+{human_extend})")
            
        self.extend_btn.setFont(QFont("Arial", self.size_profile["btn_font"]))
        self.extend_btn.clicked.connect(self.extend_timer)
        layout.addWidget(self.extend_btn)
        
        main_layout.addWidget(self.container)
        
        # Apply CSS-like styling to the inner container
        self.setStyleSheet(f"""
            QFrame#Container {{
                background-color: {self.args.bg_color};
                border: {self.args.border_width}px solid {self.args.border_color};
                border-radius: 8px;
            }}
            QLabel {{
                color: {self.args.text_color};
                background: transparent;
            }}
            QPushButton {{
                background-color: rgba(255, 255, 255, 0.1);
                color: {self.args.text_color};
                border: 1px solid rgba(255, 255, 255, 0.3);
                padding: {self.size_profile["btn_pad"]};
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: rgba(255, 255, 255, 0.2);
            }}
            QPushButton:pressed {{
                background-color: rgba(255, 255, 255, 0.3);
            }}
        """)
        
        # Set window size, adding the shadow margins
        w, h = self.size_profile["window"]
        self.resize(w + margin * 2, h + margin * 2)
        
        # Set initial position
        self.set_initial_position(w + margin * 2, h + margin * 2)
        
        # Set tooltip if provided
        if self.args.tooltip:
            self.container.setToolTip(self.args.tooltip)

    def set_initial_position(self, w, h):
        """Sets the initial window location if user passed positional arguments."""
        if not self.args.pos_name and self.args.pos_x is None and self.args.pos_y is None:
            return
            
        screen = QApplication.primaryScreen().availableGeometry()
        
        if self.args.pos_name:
            if "top" in self.args.pos_name:
                y = screen.top()
            elif "bottom" in self.args.pos_name:
                y = screen.bottom() - h
            else: # center
                y = screen.top() + (screen.height() - h) // 2
                
            if "left" in self.args.pos_name:
                x = screen.left()
            elif "right" in self.args.pos_name:
                x = screen.right() - w
            else: # center
                x = screen.left() + (screen.width() - w) // 2
                
            self.move(x, y)
        elif self.args.pos_x is not None and self.args.pos_y is not None:
            self.move(self.args.pos_x, self.args.pos_y)

    def mousePressEvent(self, event):
        """Enable dragging on left click."""
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = event.globalPosition().toPoint()
            event.accept()

    def mouseMoveEvent(self, event):
        """Move the window as the user drags."""
        if self._drag_pos is not None and event.buttons() == Qt.MouseButton.LeftButton:
            diff = event.globalPosition().toPoint() - self._drag_pos
            self.move(self.pos() + diff)
            self._drag_pos = event.globalPosition().toPoint()
            event.accept()
            
    def mouseReleaseEvent(self, event):
        """Stop dragging on release."""
        self._drag_pos = None
        event.accept()

    def update_timer(self):
        """Called every second to update the UI."""
        remaining = self.timer_logic.tick()
        self.time_label.setText(self.timer_logic.format_time())
        
        if remaining <= 0:
            self.qtimer.stop()
            self.timer_logic.running = False
            # Update to zero with correct formatting
            self.time_label.setText(self.timer_logic.format_time())
            # Execute stubbed action when timer reaches zero
            on_countdown_finished()
            # Exit application gracefully
            QApplication.quit()

    def extend_timer(self):
        """Called when the extend button is clicked."""
        self.timer_logic.extend(self.extend_seconds)
        self.time_label.setText(self.timer_logic.format_time())
        
        # If the timer had finished, restart it
        if not self.timer_logic.running:
            self.timer_logic.running = True
            self.qtimer.start(1000)
