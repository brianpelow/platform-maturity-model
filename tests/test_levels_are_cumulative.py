"""A higher level needs the lower ones."""

from maturity.assessors.repo import _determine_level
from maturity.model.evidence import EvidenceItem


def item(level: int, found: bool) -> EvidenceItem:
    return EvidenceItem(domain="d", level=level, description="x", found=found)


def test_level_four_without_level_two_is_level_one() -> None:
    assert _determine_level([item(2, False), item(4, True)]) == 1


def test_levels_without_a_check_do_not_block() -> None:
    assert _determine_level([item(2, True), item(4, True)]) == 4


def test_no_evidence_is_level_one() -> None:
    assert _determine_level([]) == 1
