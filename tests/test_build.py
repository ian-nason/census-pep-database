"""Unit tests for the Vintage 2025 PEP build (synthetic fixtures, not Census data)."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_database as b  # noqa: E402


def test_column_type_geo_codes_are_varchar():
    for c in ("SUMLEV", "STATE", "COUNTY", "PLACE", "CBSA", "MDIV", "STCOU", "LSAD"):
        assert b.column_type(c) == "VARCHAR"


def test_column_type_families():
    assert b.column_type("POPESTIMATE2025") == "BIGINT"
    assert b.column_type("ESTIMATESBASE2020") == "BIGINT"
    assert b.column_type("GQESTIMATES2023") == "BIGINT"
    assert b.column_type("RBIRTH2021") == "DOUBLE"
    assert b.column_type("PPOPCHG_2024") == "DOUBLE"
    assert b.column_type("NRANK_PPCHG2025") == "RANK"
    assert b.column_type("SEX") == "INTEGER"


def test_column_type_rejects_unpinned_names():
    with pytest.raises(b.BuildError):
        b.column_type("MYSTERY_COLUMN")


def test_convert_cell_preserves_leading_zeros():
    stats = {}
    assert b.convert_cell("STATE", "VARCHAR", "01", stats) == "01"
    assert b.convert_cell("COUNTY", "VARCHAR", "001", stats) == "001"


def test_convert_cell_rank_x_is_null_and_counted():
    stats = {}
    assert b.convert_cell("NRANK_POPEST2025", "RANK", "X", stats) is None
    assert b.convert_cell("NRANK_POPEST2025", "RANK", "7", stats) == 7
    assert stats["rank_x"] == 1


def test_convert_cell_blank_typed_cell_fails():
    with pytest.raises(b.BuildError):
        b.convert_cell("POPESTIMATE2025", "BIGINT", " ", {})


def test_decode_utf8_then_cp1252():
    assert b.decode(b"Do\xc3\xb1a Ana")[1] == "utf-8"
    text, enc = b.decode(b"Do\xf1a Ana")
    assert enc == "cp1252" and "ñ" in text


def test_sources_are_pinned_and_roles_partition():
    names = [s[0] for s in b.SOURCES]
    assert len(names) == len(set(names)) == 15
    roles = [s[1] for s in b.SOURCES]
    assert roles.count("export") == 7 and roles.count("control") == 8
    for name, role, table, rel, sha, size, lm in b.SOURCES:
        assert len(sha) == 64 and size > 0
        assert (table is None) == (role == "control")


def test_validate_sources_fails_on_tampered_bytes(tmp_path):
    # materialize dummy files; hashes will not match the pinned values
    for name, *_ in b.SOURCES:
        (tmp_path / name).write_bytes(b"not the real file")
    with pytest.raises(b.BuildError, match="GATE A"):
        b.validate_sources(tmp_path)


def test_validate_sources_fails_on_missing_file(tmp_path):
    with pytest.raises(b.BuildError, match="GATE A"):
        b.validate_sources(tmp_path)
