from datetime import datetime, timezone

import pytest

from app.domain.model.aggregates.favorite_job import FavoriteJob


def build_favorite(**overrides) -> FavoriteJob:
    values = {
        "user_id": 1,
        "job_offer_id": 2,
        "created_at": datetime(2026, 9, 30, 9, 0, tzinfo=timezone.utc),
    }
    values.update(overrides)
    return FavoriteJob(**values)


@pytest.mark.parametrize(
    "overrides",
    [{"user_id": 0}, {"user_id": -1}, {"job_offer_id": 0}, {"job_offer_id": -1}],
)
def test_favorite_job_rejects_non_positive_identifiers(overrides: dict):
    with pytest.raises(ValueError):
        build_favorite(**overrides)


def test_favorite_job_accepts_positive_identifiers():
    favorite = build_favorite()

    assert favorite.user_id == 1
    assert favorite.job_offer_id == 2
