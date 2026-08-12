"""Trio-designed tests covering gaps the public suite leaves open.

Each test names its owner, states the expected observation before running,
and calls exactly one public function.
"""

from __future__ import annotations

from snake_trio.logic import advance_body, ate_food, next_head


def test_next_head_moves_left_and_down() -> None:
    """the public suite only checks right and up."""
    # Arrange: a head away from every wall so only direction matters.
    head = (100, 100)
    # Act + Assert: expected results were written before running.
    assert next_head(head, (-1, 0), 20) == (80, 100)
    assert next_head(head, (0, 1), 20) == (100, 120)


def test_ate_food_is_false_when_only_y_differs() -> None:
    """counterexample against comparing x alone."""
    # Arrange: same x, different y; a wrong x-only comparison would say True.
    head = (20, 20)
    food = (20, 40)
    # Act + Assert: expectation written first — this must be False.
    assert ate_food(head, food) is False


def test_advance_body_single_segment_without_growth() -> None:
    """smallest snake is the tail-removal boundary."""
    # Arrange: a one-segment body, the smallest legal snake.
    body = [(40, 20)]
    # Act: move without growth, so the old tail must disappear.
    result = advance_body(body, (60, 20), grow=False)
    # Assert: only the new head remains and the input stays untouched.
    assert result == [(60, 20)]
    assert body == [(40, 20)]
