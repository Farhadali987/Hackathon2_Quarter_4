"""
Alembic migration: Create tasks read model table.
Revision ID: 002
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID, JSONB
from datetime import datetime

# revision identifiers
revision = '002'
down_revision = '001'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create tasks_read table for CQRS read model."""
    op.create_table(
        'tasks_read',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', UUID(as_uuid=True), nullable=False, index=True),
        sa.Column('title', sa.String(500), nullable=False),
        sa.Column('description', sa.Text, nullable=True),
        sa.Column('status', sa.String(20), nullable=False, index=True),

        # Phase V: New fields
        sa.Column('priority', sa.String(20), nullable=True, index=True),
        sa.Column('due_date', sa.DateTime, nullable=True, index=True),
        sa.Column('tags', JSONB, nullable=False, default=[]),
        sa.Column('recurring_pattern', JSONB, nullable=True),
        sa.Column('parent_recurring_id', UUID(as_uuid=True), nullable=True, index=True),

        # Computed fields
        sa.Column('is_overdue', sa.Boolean, default=False),

        # Timestamps
        sa.Column('completed_at', sa.DateTime, nullable=True),
        sa.Column('created_at', sa.DateTime, nullable=False, default=datetime.utcnow),
        sa.Column('updated_at', sa.DateTime, nullable=False, default=datetime.utcnow),
    )

    # Create indexes for efficient queries
    op.create_index('idx_tasks_user_status', 'tasks_read', ['user_id', 'status'])
    op.create_index('idx_tasks_user_priority', 'tasks_read', ['user_id', 'priority'])
    op.create_index('idx_tasks_user_due_date', 'tasks_read', ['user_id', 'due_date'])
    op.create_index('idx_tasks_overdue', 'tasks_read', ['is_overdue', 'due_date'])

    # Create GIN index for tags (PostgreSQL specific)
    op.execute('CREATE INDEX idx_tasks_tags ON tasks_read USING GIN (tags)')

    # Create full-text search index (PostgreSQL specific)
    op.execute('''
        ALTER TABLE tasks_read ADD COLUMN search_vector tsvector
        GENERATED ALWAYS AS (
            to_tsvector('english', coalesce(title, '') || ' ' || coalesce(description, ''))
        ) STORED
    ''')
    op.execute('CREATE INDEX idx_tasks_search ON tasks_read USING GIN (search_vector)')


def downgrade() -> None:
    """Drop tasks_read table."""
    op.drop_index('idx_tasks_search')
    op.drop_index('idx_tasks_tags')
    op.drop_index('idx_tasks_overdue')
    op.drop_index('idx_tasks_user_due_date')
    op.drop_index('idx_tasks_user_priority')
    op.drop_index('idx_tasks_user_status')
    op.drop_table('tasks_read')
