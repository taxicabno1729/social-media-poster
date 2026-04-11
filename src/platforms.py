from abc import ABC, abstractmethod
import os

class Platform(ABC):
    def __init__(self, name: str, icon_path: str):
        self.name = name
        self.icon_path = icon_path

    @abstractmethod
    def post(self, content: str) -> bool:
        """Publishes content to the platform. Returns True if successful."""
        pass

    def get_icon(self) -> str:
        """Returns the path to the platform's icon."""
        if os.path.exists(self.icon_path):
            return self.icon_path
        return "Icon not found"


class TwitterPlatform(Platform):
    def __init__(self):
        super().__init__("Twitter", "assets/twitter.svg")

    def post(self, content: str) -> bool:
        # Placeholder for actual Twitter API integration
        print(f"[{self.name}] Posting: {content}")
        return True


class LinkedInPlatform(Platform):
    def __init__(self):
        super().__init__("LinkedIn", "assets/linkedin.svg")

    def post(self, content: str) -> bool:
        # Placeholder for actual LinkedIn API integration
        print(f"[{self.name}] Posting: {content}")
        return True


class SubstackPlatform(Platform):
    def __init__(self):
        super().__init__("Substack", "assets/substack.svg")

    def post(self, content: str) -> bool:
        # Placeholder for actual Substack API integration
        print(f"[{self.name}] Posting: {content}")
        return True


class FarcasterPlatform(Platform):
    def __init__(self):
        super().__init__("Farcaster", "assets/farcaster.svg")

    def post(self, content: str) -> bool:
        # Placeholder for actual Farcaster API integration
        print(f"[{self.name}] Posting: {content}")
        return True
