"""record the plate transform of each convergence

plate_transform
    One row per convergence: the transform applied, its parameters and hull, the reference frame, and the anchors'
    median positions over the convergence's frames.

Revision ID: a0b629183ae1
Revises: 366f7817abf0
Create Date: 2026-12-09 18:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB

revision = 'a0b629183ae1'
down_revision = '366f7817abf0'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'plate_transform',
        sa.Column('pfs_visit_id', sa.Integer(), autoincrement=False, nullable=False,
                  comment='Visit of the convergence'),
        sa.Column('ref_mcs_frame_id', sa.Integer(), nullable=False,
                  comment='Home reference frame the anchors are compared with'),
        sa.Column('calib_model', sa.String(), nullable=False, comment='Calibration model of the reference'),
        sa.Column('method', sa.String(), nullable=False, comment='Transform at the end: poly2, offset or none'),
        sa.Column('mcs_frame_ids', sa.ARRAY(sa.Integer()), nullable=False,
                  comment='MCS frames of the convergence, in order'),
        sa.Column('n_frames_applied', sa.Integer(), nullable=False,
                  comment='Frames given when the transform was made; '
                          '0 if no fit was accepted and no offset taken'),
        sa.Column('params', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Parameters: poly2 x terms then y terms in basis order; offset x, y [mm]'),
        sa.Column('hull_x_mm', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Reference positions of the anchors the applied poly2 is clamped at, x [mm]'),
        sa.Column('hull_y_mm', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Reference positions of the anchors the applied poly2 is clamped at, y [mm]'),
        sa.Column('failure', sa.String(), nullable=True,
                  comment='Why the last fit was refused; NULL if it was accepted'),
        sa.Column('anchor_cobra_id', sa.ARRAY(sa.Integer()), nullable=False, comment='Anchor cobras'),
        sa.Column('anchor_ref_x_mm', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Anchors in the reference frame, x [mm]'),
        sa.Column('anchor_ref_y_mm', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Anchors in the reference frame, y [mm]'),
        sa.Column('anchor_x_mm', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment="Anchors' median over the frames, x [mm]"),
        sa.Column('anchor_y_mm', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment="Anchors' median over the frames, y [mm]"),
        sa.Column('anchor_n_seen', sa.ARRAY(sa.Integer()), nullable=False,
                  comment='Frames each anchor was seen in'),
        sa.Column('anchor_kept', sa.ARRAY(sa.Boolean()), nullable=False, comment='Anchors of the last fit'),
        sa.Column('anchor_deleted_x_mm', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Deleted residual of each anchor in the last fit, x [mm]'),
        sa.Column('anchor_deleted_y_mm', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Deleted residual of each anchor in the last fit, y [mm]'),
        sa.Column('settings', JSONB(), nullable=False,
                  comment='Cuts and bounds of the fit, apply and cobras corrected, the fit numbers'),
        sa.ForeignKeyConstraint(['pfs_visit_id'], ['pfs_visit.pfs_visit_id']),
        sa.ForeignKeyConstraint(['ref_mcs_frame_id'], ['mcs_home_reference.mcs_frame_id']),
        sa.PrimaryKeyConstraint('pfs_visit_id'),
    )


def downgrade():
    op.drop_table('plate_transform')
