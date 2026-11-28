import re

_SEMVER = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?$")


def bump(version: str, part: str = "patch") -> str:
    """Bump a semantic version. Keeps a leading 'v' and drops any pre-release tag."""
    match = _SEMVER.match(version.strip())
    if not match:
        raise ValueError(f"not a semantic version: {version!r}")
    major, minor, patch = (int(g) for g in match.groups()[:3])
    if part == "major":
        major, minor, patch = major + 1, 0, 0
    elif part == "minor":
        minor, patch = minor + 1, 0
    elif part == "patch":
        patch += 1
    else:
        raise ValueError(f"part must be major, minor or patch, not {part!r}")
    prefix = "v" if version.strip().startswith("v") else ""
    return f"{prefix}{major}.{minor}.{patch}"
