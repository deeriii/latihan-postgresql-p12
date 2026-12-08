from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = '35cb8f0cd962'
down_revision: Union[str, Sequence[str], None] = '3bae3efc67d6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column('matkul', 'deskripsi')