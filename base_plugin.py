class BaseDEPlugin:
    def get_window_title(self, pid: int) -> str:
        return ""

    def jump_to_window(self, pid: int) -> bool:
        return False
