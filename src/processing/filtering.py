"""Score ordering and group quotas for digest selection."""

from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field

from ..models import ContentItem, DigestConfig


@dataclass
class BalancedDigestResult:
    """Items and selection statistics from balanced digest filtering."""

    items: list[ContentItem]
    enabled: bool = False
    group_counts: dict[str, int] = field(default_factory=dict)
    group_limits: dict[str, int | None] = field(default_factory=dict)
    duplicate_categories: list[str] = field(default_factory=list)
    backfill_count: int = 0
    source_limit_removed: int = 0


def score_of(item: ContentItem, missing: float = -1) -> float:
    """Rank unscored items below scored items, including those scored zero."""
    analysis = item.processing.analysis if item.processing else None
    return analysis.score if analysis and analysis.score is not None else missing


def apply_balanced_digest(
    items: list[ContentItem],
    digest: DigestConfig,
    *,
    source_key_fn: Callable[[ContentItem], str] | None = None,
    warn: Callable[[str], None] | None = None,
) -> BalancedDigestResult:
    """Select in stable score order, respecting source caps, group quotas, and backfill."""
    groups = digest.category_groups
    max_items = digest.max_items
    max_items_per_source = digest.max_items_per_source
    if (
        not groups
        and max_items is None
        and digest.default_group_limit is None
        and max_items_per_source is None
    ):
        return BalancedDigestResult(items=items)

    sorted_items = sorted(items, key=score_of, reverse=True)

    source_limit_removed = 0
    if max_items_per_source is not None:
        source_counts: dict[str, int] = defaultdict(int)
        source_limited_items: list[ContentItem] = []
        for item in sorted_items:
            source_key = (
                source_key_fn(item)
                if source_key_fn is not None
                else f"{item.source_type.value}/{item.author or 'unknown'}"
            )
            if source_counts[source_key] >= max_items_per_source:
                source_limit_removed += 1
                continue
            source_counts[source_key] += 1
            source_limited_items.append(item)
        sorted_items = source_limited_items

    category_to_group: dict[str, str] = {}
    duplicates: set[str] = set()
    for key, group in groups.items():
        for category in group.categories:
            if category_to_group.setdefault(category, key) != key:
                duplicates.add(category)

    duplicate_categories = sorted(duplicates)
    if warn is not None:
        for category in duplicate_categories:
            warn(
                f"[yellow]Warning: category '{category}' is configured in multiple "
                f"groups; using '{category_to_group[category]}'.[/yellow]"
            )

    group_limits: dict[str, int | None] = {
        key: group.limit for key, group in groups.items()
    }
    group_limits.setdefault(digest.default_group, digest.default_group_limit)
    group_counts: dict[str, int] = {}
    selected: list[tuple[ContentItem, str]] = []
    overflow: list[tuple[ContentItem, str]] = []

    for item in sorted_items:
        if digest.group_by == "profile":
            category = item.processing.classification.profile if item.processing else None
        else:
            category = item.metadata.get("category")
        key = (
            category_to_group.get(category, digest.default_group)
            if isinstance(category, str)
            else digest.default_group
        )
        limit = group_limits[key]
        count = group_counts.get(key, 0)
        if limit is not None and count >= limit:
            overflow.append((item, key))
            continue

        selected.append((item, key))
        group_counts[key] = count + 1

    backfill_count = 0
    if max_items is not None:
        selected = selected[:max_items]
        if digest.fill_remaining_slots and len(selected) < max_items:
            eligible_overflow = [
                entry
                for entry in overflow
                if entry[1] in groups and groups[entry[1]].allow_backfill
            ]
            backfilled = eligible_overflow[: max_items - len(selected)]
            selected.extend(backfilled)
            backfill_count = len(backfilled)
            selected.sort(key=lambda entry: score_of(entry[0]), reverse=True)

    final_counts: dict[str, int] = {}
    for _, key in selected:
        final_counts[key] = final_counts.get(key, 0) + 1

    return BalancedDigestResult(
        items=[item for item, _ in selected],
        enabled=True,
        group_counts=final_counts,
        group_limits=group_limits,
        duplicate_categories=duplicate_categories,
        backfill_count=backfill_count,
        source_limit_removed=source_limit_removed,
    )
