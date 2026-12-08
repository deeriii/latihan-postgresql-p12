"""buat tabel matkul

Revision ID: 258cbd0da620
Revises: 5384dfc6b4b4
Create Date: 2026-12-08 19:28:42.836523

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '258cbd0da620'
down_revision: Union[str, Sequence[str], None] = '5384dfc6b4b4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
