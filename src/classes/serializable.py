from abc import ABC, abstractmethod
import json

class SerializableEntity(ABC):
    """Universal root mixin enforcing dictionary conversion and handling JSON generation."""

    @abstractmethod
    def to_dict(self) -> dict:
        """Must be implemented by every subclass to return its specific dictionary structure."""
        pass

    def to_json(self, indent: int = None) -> str:
        """Globally handles JSON serialization by calling the child's explicit to_dict layout."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)
