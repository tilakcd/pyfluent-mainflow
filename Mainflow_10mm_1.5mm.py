import os
if not os.getenv('FLUENT_PROD_DIR'):
    import ansys.fluent.core as pyfluent
    flglobals = pyfluent.setup_for_fluent(product_version="26.1.0", mode="solver", dimension=3, precision="double", processor_count=1, ui_mode="gui", graphics_driver="dx11", gpu=False)
    globals().update(flglobals)

solver.settings.setup.general.operating_conditions.reference_pressure_method = 'Connected fluid zones only'
solver.settings.setup.general.operating_conditions.used_ref_pressure_location()
solver.settings.setup.materials.database.copy_by_name(type = 'fluid', name = 'air', new_name = 'air')
solver.settings.solution.initialization.initialization_type = 'hybrid'
solver.settings.solution.initialization.hybrid_initialize()
