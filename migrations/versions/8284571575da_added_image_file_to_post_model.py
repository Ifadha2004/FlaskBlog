"""Added image_file to Post model

Revision ID: 8284571575da
Revises: 986cda7607f3
Create Date: 2024-09-20 15:58:01.056108

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import text  # Import the text function

# revision identifiers, used by Alembic.
revision = '8284571575da'
down_revision = '986cda7607f3'
branch_labels = None
depends_on = None

def upgrade():
    # Get the connection
    conn = op.get_bind()
    # Execute the PRAGMA statement using the text() method
    result = conn.execute(text("PRAGMA table_info(post);"))
    
    # Access columns by index, not by string key
    columns = [row[1] for row in result]  # The column name is at index 1
    if 'image_file' not in columns:
        with op.batch_alter_table('post') as batch_op:
            batch_op.add_column(sa.Column('image_file', sa.String(length=20)))

def downgrade():
    with op.batch_alter_table('post') as batch_op:
        batch_op.drop_column('image_file')
