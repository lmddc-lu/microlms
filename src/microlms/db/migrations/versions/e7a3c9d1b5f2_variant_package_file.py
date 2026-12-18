"""variant package file

Revision ID: e7a3c9d1b5f2
Revises: b4d738e777d9
Create Date: 2026-12-18 12:00:00.000000

Activity variants keep the file name and import time of the package they
play (``lms_activity_variant.package_filename``/``package_imported_at``),
stamped at every import and replacement. Both stay null for variants
imported before this revision and for LTI links, which have no package.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e7a3c9d1b5f2'
down_revision: Union[str, Sequence[str], None] = 'b4d738e777d9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('lms_activity_variant', sa.Column('package_filename', sa.Text(), nullable=True))
    op.add_column(
        'lms_activity_variant',
        sa.Column('package_imported_at', sa.DateTime(timezone=True), nullable=True),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('lms_activity_variant', 'package_imported_at')
    op.drop_column('lms_activity_variant', 'package_filename')
