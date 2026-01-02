"""insert initial player

Revision ID: 590c40ff9cb9
Revises: 5c3e0a996e10
Create Date: 2025-12-13 21:50:46.535908

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

from app.model.request_player import TitleList


# revision identifiers, used by Alembic.
revision: str = "590c40ff9cb9"
down_revision: Union[str, Sequence[str], None] = "5c3e0a996e10"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    users_table = sa.table(
        "players",
        sa.column("id", sa.Integer),
        sa.column("name", sa.String),
        sa.column("team", sa.String),
        sa.column("title", sa.String),
        sa.column("description", sa.String),
    )

    op.bulk_insert(
        users_table,
        [
            {
                "id": 1,
                "name": "小林 剛",
                "team": "U-NextPirates",
                "title": TitleList.LAST_PLACE_AVOIDANCE_RATE.value,
                "description": None,
            },
            {
                "id": 2,
                "name": "瑞原 明奈",
                "team": "U-NextPirates",
                "title": TitleList.MVP.value,
                "description": None,
            },
            {
                "id": 3,
                "name": "鈴木 優",
                "team": "U-NextPirates",
                "title": TitleList.MVP.value,
                "description": None,
            },
            {
                "id": 4,
                "name": "仲林 圭",
                "team": "U-NextPirates",
                "title": None,
                "description": "2022年加入",
            },
        ],
    )


def downgrade() -> None:
    """Downgrade schema."""
    pass
