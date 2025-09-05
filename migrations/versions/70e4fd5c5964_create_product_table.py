"""Create product table

Revision ID: 70e4fd5c5964
Revises: a9ef9577042c
Create Date: 2025-09-05 23:21:09.718908

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlalchemy.dialects.postgresql as pg


# revision identifiers, used by Alembic.
revision: str = '70e4fd5c5964'
down_revision: Union[str, Sequence[str], None] = 'a9ef9577042c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        'products',
        sa.Column('id', pg.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('category_id', pg.UUID(as_uuid=True), nullable=False),
        sa.Column('brand_id', pg.UUID(as_uuid=True), nullable=False),
        sa.Column('name', sa.String(150), nullable=False),
        sa.Column('sku', sa.String(100), unique=True),
        sa.Column('price', sa.Numeric(12,2), nullable=False),
        sa.Column('stock', sa.Integer, server_default='0'),
        sa.Column('description', sa.Text),
        sa.Column('created_at', sa.TIMESTAMP, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.TIMESTAMP, server_default=sa.text('NOW()')),
        sa.ForeignKeyConstraint(['category_id'], ['categories.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['brand_id'], ['brands.id'], ondelete='CASCADE'),
    )


def downgrade():
    op.drop_table('products')
