import pytest

from main import read_fragments, solve

# ---------- Longest chain search ----------


# Chain length for different data sets
@pytest.mark.parametrize(
    "fragments, expected_length",
    [
        ([], 0),  # empty input
        (["1122"], 1),  # single fragment
        (["1234", "3412"], 2),  # cycle
        (["1122", "2233", "5566"], 2),  # one fragment cannot be attached
    ],
)
def test_path_length(fragments, expected_length):
    assert len(solve(fragments)) == expected_length


# Chain validity when there is a branch
def test_chain_is_valid():
    path = solve(["1122", "2233", "2244"])

    assert len(path) == 2  # maximum length
    assert len(set(path)) == len(path)  # no repeated fragments
    assert all(a[-2:] == b[:2] for a, b in zip(path, path[1:]))  # joints match


# ---------- File reading ----------


# Only valid fragments are read
def test_read_fragments(tmp_path):
    file = tmp_path / "data.txt"
    file.write_text("1122\nabc\n2233", encoding="utf-8")

    assert read_fragments(file) == ["1122", "2233"]


# A missing file raises FileNotFoundError
def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_fragments(tmp_path / "none.txt")
