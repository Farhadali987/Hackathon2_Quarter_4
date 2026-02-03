"""
Alembic migration: Create event store table.
Revision ID: 001
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID, JSONB
from datetime import datetime

# revision identifiers
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create event store table for event sourcing."""
    op.create_table(
        'events',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('aggregate_id', UUID(as_uuid=True), nullable=False, index=True),
        sa.Column('aggregate_type', sa.String(50), nullable=False),
        sa.Column('event_type', sa.String(100), nullable=False, index=True),
        sa.Column('event_data', JSONB, nullable=False),
        sa.Column('metadata', JSONB, nullable=True),
        sa.Column('version', sa.Integer, nullable=False),
        sa.Column('created_at', sa.DateTime, nullable=False, default=datetime.utcnow, index=True),
        sa.Column('user_id', UUID(as_uuid=True), nullable=False, index=True),
        sa.Column('correlation_id', UUID(as_uuid=True), nullable=True),
    )

    # Create index for efficient event replay
    op.create_index(
        'idx_events_aggregate_version',
        'events',
        ['aggregate_id', 'version'],
        unique=True
    )

    # Create index for event type queries
    op.create_index(
        'idx_events_type_created',
        'events',
        ['event_type', 'created_at']
    )


def downgrade() -> None:
    """Drop event store table."""
    op.drop_index('idx_events_type_created')
    op.drop_index('idx_events_aggregate_version')
    op.drop_table('events')
