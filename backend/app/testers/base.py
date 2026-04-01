from abc import ABC, abstractmethod


class BaseTester(ABC):
    name: str = "base_tester"
    weight: int = 0

    @abstractmethod
    def run(self, parsed_email) -> dict:
        """
        Must return:
        {
            "tester": str,
            "score": int,
            "reason": str | None
        }
        """
        pass
