"""Site metadata validation and schema extraction."""
from dataclasses import dataclass, asdict
from typing import Dict, Any, List

@dataclass
class SiteMetadata:
    title: str
    slug: str
    tags: List[str]
    is_published: bool = False

    def validate(self) -> bool:
        if not isinstance(self.title, str) or not isinstance(self.slug, str):
            return False
        return bool(self.title.strip() and self.slug.strip())

    def normalized_tags(self) -> List[str]:
        """Return deduplicated, stripped, lowercase non-empty tags in order."""
        seen = set()
        result: List[str] = []
        for tag in self.tags or []:
            if not isinstance(tag, str):
                continue
            cleaned = tag.strip().lower()
            if cleaned and cleaned not in seen:
                seen.add(cleaned)
                result.append(cleaned)
        return result

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
