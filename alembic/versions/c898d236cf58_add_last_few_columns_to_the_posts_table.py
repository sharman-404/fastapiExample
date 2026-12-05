#this field is no operational because
# the database already contains 'published'
# and 'created_at' columns in the posts table.

"""add last few columns to the posts table

Revision ID: c898d236cf58
Revises: 13cf578be8cc
Create Date: 2026-12-03 12:44:25.667522

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c898d236cf58'
down_revision: Union[str, Sequence[str], None] = '13cf578be8cc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    #op.add_column('posts', sa.Column('published', sa.Boolean(), nullable=False, server_default='TRUE'))
    #op.add_column('posts', sa.Column('created_at', sa.TIMESTAMP(timezone=True), nullable=False, server_default=sa.text('now()')))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    #op.drop_column('posts', 'published')
    #op.drop_column('posts', 'created_at')
    pass
