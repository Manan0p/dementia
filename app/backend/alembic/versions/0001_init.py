"""
Initial schema creation per specification.
"""
from alembic import op
import sqlalchemy as sa
import uuid
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '0001_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table('users',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('age', sa.Integer()),
        sa.Column('sex', sa.String()),
        sa.Column('education_years', sa.Integer()),
        sa.Column('primary_language', sa.String()),
        sa.Column('consented', sa.Boolean(), default=False)
    )

    op.create_table('sessions',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('users.id'), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('language', sa.String()),
        sa.Column('device', sa.String()),
        sa.Column('snr_db', sa.Float()),
        sa.Column('status', sa.String()),
        sa.Column('version', sa.String())
    )

    op.create_table('tasks',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('session_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('sessions.id'), nullable=False),
        sa.Column('type', sa.String()),
        sa.Column('started_at', sa.DateTime()),
        sa.Column('ended_at', sa.DateTime()),
        sa.Column('duration_ms', sa.Integer()),
        sa.Column('meta', sa.JSON())
    )

    op.create_table('assets',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('session_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('sessions.id'), nullable=False),
        sa.Column('task_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('tasks.id'), nullable=True),
        sa.Column('kind', sa.String()),
        sa.Column('uri', sa.Text()),
        sa.Column('sha256', sa.String()),
        sa.Column('duration_s', sa.Float())
    )

    op.create_table('features',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('session_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('sessions.id'), nullable=False),
        sa.Column('speech_acoustic', sa.JSON()),
        sa.Column('speech_text', sa.JSON()),
        sa.Column('cognitive', sa.JSON()),
        sa.Column('demographics', sa.JSON())
    )

    op.create_table('scores',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('session_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('sessions.id'), nullable=False),
        sa.Column('head_speech_acoustic_prob', sa.Float()),
        sa.Column('head_speech_text_prob', sa.Float()),
        sa.Column('head_cognitive_prob', sa.Float()),
        sa.Column('fused_prob', sa.Float()),
        sa.Column('calibrated_prob', sa.Float()),
        sa.Column('risk_int', sa.Integer()),
        sa.Column('band', sa.String()),
        sa.Column('shap_top', sa.JSON())
    )

    op.create_table('model_versions',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('speech_acoustic_uri', sa.Text()),
        sa.Column('speech_text_uri', sa.Text()),
        sa.Column('cognitive_uri', sa.Text()),
        sa.Column('fusion_uri', sa.Text()),
        sa.Column('calibration_uri', sa.Text()),
        sa.Column('feature_schema_sha', sa.String())
    )


def downgrade() -> None:
    op.drop_table('model_versions')
    op.drop_table('scores')
    op.drop_table('features')
    op.drop_table('assets')
    op.drop_table('tasks')
    op.drop_table('sessions')
    op.drop_table('users')
