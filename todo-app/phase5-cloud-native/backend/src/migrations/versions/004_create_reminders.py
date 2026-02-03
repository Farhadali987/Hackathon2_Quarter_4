"""
Alembic migration: Create reminders table.
Revision ID: 004
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime

# revision identifiers
revision = '004'
down_revision = '003'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create reminders table."""
    op.create_table(
        'reminders',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('task_id', UUID(as_uuid=True), sa.ForeignKey('tasks.id', ondelete='CASCADE'), nullable=False, index=True),
        sa.Column('user_id', UUID(as_uuid=True), nullable=False, index=True),
        sa.Column('remind_at', sa.DateTime, nullable=False, index=True),
        sa.Column('status', sa.String(20), default='pending', index=True),
        sa.Column('snooze_until', sa.DateTime, nullable=True),
        sa.Column('created_at', sa.DateTime, nullable=False, default=datetime.utcnow),
    )

    # Create indexes for efficient queries
    op.create_index('idx_reminders_user_status', 'reminders', ['user_id', 'status'])
    op.create_index('idx_reminders_remind_at_status', 'reminders', ['remind_at', 'status'])


def downgrade() -> None:
    """Drop reminders table."""
    op.drop_index('idx_reminders_remind_at_status')
    op.drop_index('idx_reminders_user_status')
    op.drop_table('reminders')
