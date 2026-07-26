import os


def safe_join(base_dir, member_path):
    """
    Resolve member_path under base_dir and verify it can't escape it
    (guards against zip-slip / tar-slip path traversal in archive members).
    Raises ValueError if the resolved path would land outside base_dir.
    """
    base_dir = os.path.abspath(base_dir)
    target = os.path.abspath(os.path.join(base_dir, member_path))
    if target != base_dir and not target.startswith(base_dir + os.sep):
        raise ValueError(f"Unsafe path in archive member: {member_path!r}")
    return target


def safe_extract_zip(zip_ref, extract_dir):
    """Extract a ZipFile member-by-member, skipping any entry that would escape extract_dir."""
    for member in zip_ref.namelist():
        try:
            safe_join(extract_dir, member)
        except ValueError:
            print(f"[Skip] Unsafe zip entry: {member}")
            continue
        zip_ref.extract(member, extract_dir)


def safe_extract_tar(tar_ref, extract_dir):
    """Extract a TarFile, skipping any entry that would escape extract_dir."""
    if hasattr(tar_ref, "extraction_filter"):
        # Python 3.12+: reject unsafe members (traversal, symlinks outside, etc.)
        tar_ref.extractall(extract_dir, filter="data")
        return

    safe_members = []
    for member in tar_ref.getmembers():
        try:
            safe_join(extract_dir, member.name)
        except ValueError:
            print(f"[Skip] Unsafe tar entry: {member.name}")
            continue
        safe_members.append(member)
    tar_ref.extractall(extract_dir, members=safe_members)
