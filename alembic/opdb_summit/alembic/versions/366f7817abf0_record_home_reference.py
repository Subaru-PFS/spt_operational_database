"""record the cobraHome frames identified by the calibration model's FIBER_REFERENCE

mcs_home_reference
    One row per frame: the model mapped, the polynomial from the model to the frame, the
    matching parameters, the quality numbers and whether the frame was validated.  The
    identification itself is the frame's cobra_match rows.

Revision ID: 366f7817abf0
Revises: c7e3a91d5b28
Create Date: 2026-12-09 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

revision = '366f7817abf0'
down_revision = 'c7e3a91d5b28'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'mcs_home_reference',
        sa.Column('mcs_frame_id', sa.Integer(), autoincrement=False, nullable=False,
                  comment='MCS frame identifier as generated from Gen2'),
        sa.Column('calib_model', sa.String(), nullable=False,
                  comment='Calibration model whose FIBER_REFERENCE was mapped, e.g. ALL_20261208_03'),
        sa.Column('poly_order', sa.Integer(), nullable=False,
                  comment='Order of the polynomial from the model to the frame'),
        sa.Column('coeff_x', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Coefficients of x [mm]: terms (x/200)^a (y/200)^(n-a), n = 0..order, a = 0..n'),
        sa.Column('coeff_y', sa.ARRAY(sa.FLOAT()), nullable=False,
                  comment='Coefficients of y [mm], same terms as coeff_x'),
        sa.Column('match_radius_mm', sa.REAL(), nullable=False,
                  comment='Radius a mapped reference takes its spot within [mm]'),
        sa.Column('max_residual_mm', sa.REAL(), nullable=False,
                  comment='Residual beyond which a working cobra is left out of the fit [mm]'),
        sa.Column('n_working', sa.Integer(), nullable=False,
                  comment='Working cobras with a reference'),
        sa.Column('n_matched', sa.Integer(), nullable=False,
                  comment='Working cobras matched to their reference'),
        sa.Column('n_fit', sa.Integer(), nullable=False,
                  comment='Working cobras in the final fit'),
        sa.Column('n_clipped', sa.Integer(), nullable=False,
                  comment='Matched working cobras left out of the final fit'),
        sa.Column('rms_um', sa.REAL(), nullable=False,
                  comment='rms residual of the final fit [um]'),
        sa.Column('n_leftover', sa.Integer(), nullable=False,
                  comment='Cobras matched within their reach to a spot no reference took'),
        sa.Column('n_spots_left', sa.Integer(), nullable=False,
                  comment='Spots, fiducials excluded, matched to no cobra'),
        sa.Column('validated', sa.Boolean(), nullable=False,
                  comment='Whether the frame passed the checks and serves as the home reference'),
        sa.ForeignKeyConstraint(['mcs_frame_id'], ['mcs_exposure.mcs_frame_id']),
        sa.PrimaryKeyConstraint('mcs_frame_id'),
    )


def downgrade():
    op.drop_table('mcs_home_reference')
