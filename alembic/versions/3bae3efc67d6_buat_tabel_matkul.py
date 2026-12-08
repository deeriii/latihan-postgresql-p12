"""buat tabel matkul

Revision ID: 3bae3efc67d6
Revises: 258cbd0da620
Create Date: 2026-12-08 19:29:06.211724

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3bae3efc67d6'
down_revision: Union[str, Sequence[str], None] = '258cbd0da620'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
