import argparse
import sys
import os
from PyQt6.QtWidgets import QApplication
from .gui import CountdownApp

def parse_args():
    parser = argparse.ArgumentParser(description="A highly portable Python countdown application for Linux desktops.")
    parser.add_argument("-t", "--time", type=int, default=300, 
                        help="Total countdown time in seconds (default: 300)")
    parser.add_argument("-e", "--extend", type=int, default=60, 
                        help="Amount to extend the timer in seconds (default: 60)")
    parser.add_argument("--bg-color", type=str, default="#1e1e2e", 
                        help="Background color (hex or named, default: #1e1e2e)")
    parser.add_argument("--text-color", type=str, default="#ff6600", 
                        help="Text color (hex or named, default: #ff6600 (burnt orange))")
    parser.add_argument("--border-color", type=str, default="#3f3f46", 
                        help="Border color (hex or named, default: #3f3f46)")
    parser.add_argument("--border-width", type=int, default=1, 
                        help="Border width in pixels (default: 1)")
    parser.add_argument("--tooltip", type=str, default=None,
                        help="Tooltip message to show on hover")
    parser.add_argument("--size", type=str, choices=["nano", "tiny", "small", "standard", "large", "jumbo"], default="standard",
                        help="Size profile of the application (default: standard)")
    parser.add_argument("--pos-x", type=int, default=None, 
                        help="X coordinate for window position")
    parser.add_argument("--pos-y", type=int, default=None, 
                        help="Y coordinate for window position")
    parser.add_argument("--pos-name", type=str, default=None,
                        choices=["top-left", "top-center", "top-right", 
                                 "center-left", "center", "center-right", 
                                 "bottom-left", "bottom-center", "bottom-right"],
                        help="Named position on screen (overrides pos-x/pos-y)")
    
    return parser.parse_args()

def main():
    args = parse_args()
    
    # Cap the extend amount so it doesn't exceed the total countdown time
    args.extend = min(args.extend, args.time)
    
    # Suppress noisy dbus warnings from Qt
    os.environ["QT_LOGGING_RULES"] = "qt.qpa.*=false;qt.qpa.theme.gnome=false"
    
    app = QApplication(sys.argv)
    # Using Fusion style for a clean cross-platform look
    app.setStyle("Fusion") 
    
    window = CountdownApp(args)
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
