"""buat tabel matkul

Revision ID: 5384dfc6b4b4
Revises: 8df166faee3e
Create Date: 2026-12-08 19:26:16.139215

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5384dfc6b4b4'
down_revision: Union[str, Sequence[str], None] = '8df166faee3e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
