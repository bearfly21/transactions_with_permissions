"""Make role.description nullable

Revision ID: 8416de04e448
Revises: 5f9f7b3202a5
Create Date: 2025-09-27 10:21:50.019002

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8416de04e448'
down_revision: Union[str, Sequence[str], None] = '5f9f7b3202a5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade():
    # 1. Переименовать старую таблицу
    op.rename_table('roles', 'roles_old')

    # 2. Создать новую таблицу с nullable=True
    op.create_table(
        'roles',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String, nullable=False, unique=True),
        sa.Column('description', sa.String, nullable=True),  # nullable=True ✅
    )

    # 3. Скопировать данные
    op.execute("""
        INSERT INTO roles (id, name, description)
        SELECT id, name, description FROM roles_old
    """)

    # 4. Удалить старую таблицу
    op.drop_table('roles_old')


def downgrade():
    # Аналогично, в обратном порядке
    op.rename_table('roles', 'roles_new')

    op.create_table(
        'roles',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String, nullable=False, unique=True),
        sa.Column('description', sa.String, nullable=False),  # nullable=False ❌
    )

    op.execute("""
        INSERT INTO roles (id, name, description)
        SELECT id, name, description FROM roles_new
    """)

    op.drop_table('roles_new')
