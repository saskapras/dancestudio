# === Stage 54: Постраничная навигация ===
# Project: DanceStudio
"""Page navigation 'next/previous' abstraction for DanceStudio,
decoupled from the real terminal so it can be unit-tested."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    """A single page of a paginated collection."""

    number: int
    total_pages: int
    items: list


class PageNavigator:
    """Moves a cursor across pages without touching sys.stdin/sys.stdout.

    The navigation logic is intentionally free of any real terminal I/O so
    it can be driven directly from tests with an injected callback.
    """

    def __init__(self, pages: list) -> None:
        self.pages = list(pages)
        self._current = 0
        if not self.pages:
            self._current = -1

    @property
    def current(self) -> Page | None:
        """Return the page the cursor points at, or None when empty."""
        if 0 <= self._current < len(self.pages):
            return self.pages[self._current]
        return None

    @property
    def current_index(self) -> int:
        """Zero-based index of the active page (or -1 when empty)."""
        return self._current

    @property
    def is_first(self) -> bool:
        """True when the cursor sits on the first page."""
        return self._current == 0

    @property
    def is_last(self) -> bool:
        """True when the cursor sits on the last page."""
        return self._current == len(self.pages) - 1

    def move_to(self, target: int) -> Page | None:
        """Clamp an arbitrary page number into range and return it."""
        if not self.pages:
            self._current = -1
            return None
        self._current = max(0, min(target, len(self.pages) - 1))
        return self.current

    def next(self) -> Page | None:
        """Advance to the following page, or stop at the last one."""
        if self.is_last:
            return self.current
        self._current += 1
        return self.current

    def previous(self) -> Page | None:
        """Step back to the preceding page, or stop at the first one."""
        if self.is_first:
            return self.current
        self._current -= 1
        return self.current

    def __iter__(self) -> "PageNavigator":
        """Yield every page in order so callers can enumerate them."""
        for page in self.pages:
            yield page

    def __repr__(self) -> str:
        """Human-readable snapshot of the current position."""
        page = self.current
        if page is None:
            return f"PageNavigator(empty)"
        return (
            f"PageNavigator(current={page.number}, "
            f"of {page.total_pages})"
        )


def build_pages(items: list, per_page: int) -> list[Page]:
    """Group a flat list into fixed-size pages.

    The very last page is only created when it actually carries items, so
    an empty collection yields no pages at all.
    """
    pages: list[Page] = []
    for start in range(0, len(items), per_page):
        chunk = items[start:start + per_page]
        pages.append(
            Page(number=start // per_page + 1, total_pages=len(pages) + 1, items=chunk)
        )
    return pages


def render_current_page(navigator: PageNavigator, label: str = "Pages") -> str:
    """Return a formatted string for the active page.

    Kept as a tiny helper so the module stays self-contained and testable
    without depending on the real terminal for its output.
    """
    page = navigator.current
    if page is None:
        return f"{label}: (no pages)"
    return f"{label} {page.number} / {page.total_pages}"


def demo(navigator: PageNavigator) -> None:
    """Tiny self-contained demonstration loop for manual runs."""
    page = navigator.current
    while page is not None:
        print(render_current_page(navigator))
        page = navigator.next()
