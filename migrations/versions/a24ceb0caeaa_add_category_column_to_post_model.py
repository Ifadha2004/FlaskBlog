"""Add category column to Post model

Revision ID: a24ceb0caeaa
Revises: 8284571575da
Create Date: 2024-09-23 14:04:06.413132

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'a24ceb0caeaa'
down_revision = '8284571575da'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('post', schema=None) as batch_op:
        batch_op.add_column(sa.Column('category', sa.String(length=100), nullable=False, server_default='Uncategorized'))

def downgrade():
    with op.batch_alter_table('post', schema=None) as batch_op:
        batch_op.drop_column('category')

