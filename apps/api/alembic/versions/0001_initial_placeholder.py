"""Initial migration placeholder.

Revision ID: 0001_initial_placeholder
Revises:
Create Date: 2026-03-30
"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "0001_initial_placeholder"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create initial tables (placeholder for generated migration)."""

    # TODO: Replace with autogen migration commands once DB schema is finalized.
    pass


def downgrade() -> None:
    """Rollback initial tables (placeholder)."""

    pass
