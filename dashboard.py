from typing import Dict, Any, List

class Dashboard:
    def __init__(self, history: List[Dict[str, Any]]):
        self.history = history

    def total_interviews(self) -> int:
        return len(self.history)

    def average_score(self) -> float:
        if not self.history:
            return 0.0
        return round(sum(item["percentage"] for item in self.history) / len(self.history), 2)

    def strongest_domain(self) -> str:
        return self._domain_by_average(highest=True)

    def weakest_domain(self) -> str:
        return self._domain_by_average(highest=False)

    def _domain_by_average(self, highest: bool) -> str:
        if not self.history:
            return "N/A"
        domain_stats = {}
        for item in self.history:
            domain_stats.setdefault(item["domain"], []).append(item["percentage"])
        averages = [
            (domain, sum(percentages) / len(percentages))
            for domain, percentages in domain_stats.items()
        ]
        averages.sort(key=lambda x: x[1], reverse=highest)
        return averages[0][0] if averages else "N/A"

    def recent_history(self) -> List[Dict[str, Any]]:
        return self.history[:5]
