# === Stage 49: Подсказки команд ===
# Project: DanceStudio
import difflib


def find_similar_command(query, candidates):
    """Return the best fuzzy match for query among candidates.

    Falls back to a list of suggestions (up to 5) when no candidate
    is close enough to be considered a confident match.
    """
    candidates = list(candidates)
    if not candidates:
        return None

    matches = difflib.get_close_matches(query, candidates, n=1, cutoff=0.6)
    if matches:
        return matches[0]

    suggestions = difflib.get_close_matches(query, candidates, n=5, cutoff=0.4)
    return suggestions if suggestions else None


def suggest_command(query, candidates):
    """Return a human-readable correction hint for a mistyped command.

    Examples:
        ('joing', ['join']) -> 'Joining: did you mean "join"?'
        ('joing', ['join', 'join_group']) -> 'Did you mean "join" or "join_group"?'
        ('joing', ['start', 'stop']) -> 'No suggestion found.'
    """
    best = find_similar_command(query, candidates)
    if best is None:
        return 'No suggestion found.'

    if len(candidates) == 1:
        return f'Did you mean "{best}"?'

    options = ', '.join(f'"{c}"' for c in candidates)
    return f'Did you mean "{best}" or {options}?'


def suggest_group_name(name, known_names):
    """Return a correction hint for a mistyped group name.

    Examples:
        ('Jazz', ['Jazz Fusion']) -> 'Did you mean "Jazz Fusion"?'
        ('Jazz', ['Jazz Fusion', 'Jazz Steps']) -> 'Did you mean "Jazz Fusion" or "Jazz Steps"?'
    """
    best = find_similar_command(name, known_names)
    if best is None:
        return None

    if len(known_names) == 1:
        return f'Did you mean "{best}"?'

    options = ', '.join(f'"{g}"' for g in known_names)
    return f'Did you mean "{best}" or {options}?'
