"""Migration script to add Conversation and Message tables to the database."""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '003_chatbot_tables'
down_revision = '002_existing_tables'  # Replace with your actual previous revision
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create conversations table
    op.create_table(
        'conversations',
        sa.Column('id', sa.String(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(length=255), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.Column('metadata', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create messages table
    op.create_table(
        'messages',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('conversation_id', sa.String(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('role', sa.String(length=20), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('timestamp', sa.DateTime(), nullable=True),
        sa.Column('metadata', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.ForeignKeyConstraint(['conversation_id'], ['conversations.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create indexes
    op.create_index('idx_user_id_conversations', 'conversations', ['user_id'])
    op.create_index('idx_created_at_conversations', 'conversations', ['created_at'])
    
    op.create_index('idx_conversation_id_messages', 'messages', ['conversation_id'])
    op.create_index('idx_timestamp_messages', 'messages', ['timestamp'])
    op.create_index('idx_user_id_messages', 'messages', ['user_id'])
    op.create_index('idx_conversation_timestamp_messages', 'messages', ['conversation_id', 'timestamp'])


def downgrade() -> None:
    # Drop indexes
    op.drop_index('idx_conversation_timestamp_messages', table_name='messages')
    op.drop_index('idx_user_id_messages', table_name='messages')
    op.drop_index('idx_timestamp_messages', table_name='messages')
    op.drop_index('idx_conversation_id_messages', table_name='messages')
    
    op.drop_index('idx_created_at_conversations', table_name='conversations')
    op.drop_index('idx_user_id_conversations', table_name='conversations')
    
    # Drop tables
    op.drop_table('messages')
    op.drop_table('conversations')