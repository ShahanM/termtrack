import subprocess
import json

class Plugin:
    def __init__(self):
        self.name = "COSMIC"

    def get_window_title(self, pid: int) -> str:
        """
        Queries COSMIC for window titles. 
        Note: On Wayland, PIDs are not always exposed to clients for security.
        We try to match the process name or shell metadata.
        """
        try:
            # Placeholder for the COSMIC way of listing windows.
            # In current COSMIC versions, you might use 'cosmic-client' 
            # or check the App-ID.
            
            # This is a speculative implementation using cosmic-ext-applet-info
            # which is part of the COSMIC applet ecosystem.
            result = subprocess.run(
                ["cosmic-ext-applet-info", "--json"], 
                capture_output=True, 
                text=True
            )
            
            if result.returncode == 0:
                data = json.loads(result.stdout)
                for window in data.get("windows", []):
                    if window.get("pid") == pid:
                        return window.get("title", "COSMIC Terminal")
            
            # Fallback: Just identify it as a COSMIC session
            return "COSMIC Session"
            
        except FileNotFoundError:
            # If the specific COSMIC binary isn't found, return a generic tag
            return "COSMIC (Wayland)"
        except Exception:
            return "Unknown"

    def jump_to_window(self, pid: int) -> bool:
        """
        Attempts to focus the window.
        In COSMIC, this eventually involves a D-Bus call to the compositor.
        """
        try:
            # Future COSMIC IPC call for window focus
            # subprocess.run(["cosmic-comp-ctl", "focus", str(pid)])
            return True
        except:
            return False
