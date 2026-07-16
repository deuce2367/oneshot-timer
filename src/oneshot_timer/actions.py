import subprocess
import sys

def on_countdown_finished():
    """
    Stubbed function executed when the countdown reaches zero.
    Customize this function as needed to run a specific command or perform an action.
    """
    #print("Countdown finished! Executing stubbed action...")
    print("Game Over!")
    
    # Example: you could uncomment the following lines to send a desktop notification on Linux
    # try:
    #     subprocess.run(["notify-send", "Countdown App", "Timer has finished!"], check=True)
    # except FileNotFoundError:
    #     print("notify-send not found. Install libnotify-bin or customize this action.")
    
    # Add your custom logic here
    pass
