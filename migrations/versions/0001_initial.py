from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("tenants", sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True), sa.Column("name", sa.String(160), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_table("connected_accounts", sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True), sa.Column("tenant_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False), sa.Column("provider", sa.String(24), nullable=False), sa.Column("provider_subject", sa.String(255), nullable=False), sa.Column("email_address", sa.String(320), nullable=False), sa.Column("encrypted_token", sa.Text(), nullable=False), sa.Column("token_expires_at", sa.DateTime(timezone=True)), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False), sa.UniqueConstraint("provider", "provider_subject", name="uq_provider_subject"))
    op.create_index("ix_connected_accounts_tenant_id", "connected_accounts", ["tenant_id"])
    op.create_table("email_messages", sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True), sa.Column("account_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("connected_accounts.id", ondelete="CASCADE"), nullable=False), sa.Column("provider_message_id", sa.String(512), nullable=False), sa.Column("thread_id", sa.String(512)), sa.Column("sender", sa.String(320), nullable=False), sa.Column("subject", sa.String(998), nullable=False), sa.Column("body_text", sa.Text(), nullable=False), sa.Column("received_at", sa.DateTime(timezone=True)), sa.Column("classification", sa.String(48)), sa.Column("is_read", sa.Boolean(), nullable=False), sa.UniqueConstraint("account_id", "provider_message_id", name="uq_account_message"))
    op.create_index("ix_email_messages_account_id", "email_messages", ["account_id"])
    op.create_table("conversation_memories", sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True), sa.Column("tenant_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False), sa.Column("account_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("connected_accounts.id", ondelete="CASCADE"), nullable=False), sa.Column("thread_id", sa.String(512), nullable=False), sa.Column("summary", sa.Text(), nullable=False), sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_conversation_memories_tenant_id", "conversation_memories", ["tenant_id"])
    op.create_index("ix_conversation_memories_account_id", "conversation_memories", ["account_id"])
    op.create_index("ix_conversation_memories_thread_id", "conversation_memories", ["thread_id"])
    op.create_table("follow_ups", sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True), sa.Column("tenant_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False), sa.Column("account_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("connected_accounts.id", ondelete="CASCADE"), nullable=False), sa.Column("thread_id", sa.String(512), nullable=False), sa.Column("due_at", sa.DateTime(timezone=True), nullable=False), sa.Column("status", sa.String(24), nullable=False), sa.Column("attempts", sa.Integer(), nullable=False))
    op.create_index("ix_follow_ups_tenant_id", "follow_ups", ["tenant_id"])
    op.create_index("ix_follow_ups_account_id", "follow_ups", ["account_id"])
    op.create_index("ix_follow_ups_due_at", "follow_ups", ["due_at"])
    op.create_index("ix_follow_ups_status", "follow_ups", ["status"])
    op.create_table("audit_events", sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True), sa.Column("tenant_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("tenants.id", ondelete="SET NULL")), sa.Column("event_type", sa.String(80), nullable=False), sa.Column("detail", sa.Text(), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_audit_events_tenant_id", "audit_events", ["tenant_id"])

def downgrade():
    for table in ("audit_events", "follow_ups", "conversation_memories", "email_messages", "connected_accounts", "tenants"):
        op.drop_table(table)
