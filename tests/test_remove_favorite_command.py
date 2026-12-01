import pytest

from app.application.internal.command_services.default_job_search_command_service import (
    DefaultJobSearchCommandService,
)
from app.domain.model.commands.remove_favorite_job_command import RemoveFavoriteJobCommand


class OfferRepositoryStub:
    async def upsert_many(self, offers):
        return offers

    async def find_by_id(self, job_offer_id):
        return None


class FavoriteRepositorySpy:
    def __init__(self, removed: bool) -> None:
        self.removed = removed
        self.removals: list[tuple[int, int]] = []

    async def add(self, favorite_job):
        return True

    async def remove(self, user_id, job_offer_id):
        self.removals.append((user_id, job_offer_id))
        return self.removed

    async def list_for_user(self, user_id, offset, limit):
        return [], 0


class CommitSpy:
    def __init__(self) -> None:
        self.calls = 0

    async def __call__(self) -> None:
        self.calls += 1


@pytest.mark.parametrize(("removed", "expected_commits"), [(True, 1), (False, 0)])
@pytest.mark.asyncio
async def test_remove_favorite_commits_only_when_the_favorite_existed(
    removed: bool, expected_commits: int
):
    favorites = FavoriteRepositorySpy(removed=removed)
    commit = CommitSpy()
    service = DefaultJobSearchCommandService(object(), OfferRepositoryStub(), favorites, commit)

    result = await service.handle_remove_favorite(
        RemoveFavoriteJobCommand(user_id=7, job_offer_id=9)
    )

    assert result is removed
    assert favorites.removals == [(7, 9)]
    assert commit.calls == expected_commits
