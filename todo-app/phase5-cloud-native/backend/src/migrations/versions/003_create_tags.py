"""
Alembic migration: Create tags and task_tags tables.
Revision ID: 003
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime

# revision identifiers
revision = '003'
down_revision = '002'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create tags and task_tags tables."""
    # Create tags table
    op.create_table(
        'tags',
        sa.Column('id', UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', UUID(as_uuid=True), nullable=False, index=True),
        sa.Column('name', sa.String(50), nullable=False),
        sa.Column('color', sa.String(7), default='#3B82F6'),
        sa.Column('created_at', sa.DateTime, nullable=False, default=datetime.utcnow),
    )

    # Create unique constraint on user_id + name
    op.create_index('idx_tags_user_name', 'tags', ['user_id', 'name'], unique=True)

    # Create task_tags junction table
    op.create_table(
        'task_tags',
        sa.Column('task_id', UUID(as_uuid=True), sa.ForeignKey('tasks.id', ondelete='CASCADE'), primary_key=True),
        sa.Column('tag_id', UUID(as_uuid=True), sa.ForeignKey('tags.id', ondelete='CASCADE'), primary_key=True),
        sa.Column('created_at', sa.DateTime, nullable=False, default=datetime.utcnow),
    )

    # Create indexes for efficient queries
    op.create_index('idx_task_tags_task', 'task_tags', ['task_id'])
    op.create_index('idx_task_tags_tag', 'task_tags', ['tag_id'])


def downgrade() -> None:
    """Drop tags and task_tags tables."""
    op.drop_index('idx_task_tags_tag')
    op.drop_index('idx_task_tags_task')
    op.drop_table('task_tags')
    op.drop_index('idx_tags_user_name')
    op.drop_table('tags')
