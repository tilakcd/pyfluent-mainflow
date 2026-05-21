import os
import ansys.fluent.core as pyfluent

#input data
case_file = r"C:\Users\sim\OneDrive - InflowControl AS\Desktop\CFD Gas AICV\pyfluent\Main flow_pyF\Mainflow_10mm_1.5mm_1bardP.cas.h5"

solver = pyfluent.launch_fluent(processor_count=10)
solver.settings.file.read(file_type="case", file_name=case_file)
out_dir = r"C:\Users\sim\OneDrive - InflowControl AS\Desktop\CFD Gas AICV\pyfluent\Main flow_pyF"
 #read case file
solver.settings.file.read(file_type="case", file_name=case_file)

solver.settings.setup.general.operating_conditions.operating_pressure = 8000000
bc = solver.settings.setup.boundary_conditions 
bc['inlet'].momentum.gauge_total_pressure = 0
bc['inlet'].thermal.total_temperature = 294.15
bc['outlet'].momentum.gauge_pressure = 0
bc['outlet'].thermal.backflow_total_temperature = 294.15

# Initialize ONCE (warm-start thereafter)
solver.settings.solution.initialization.hybrid_initialize()

# Iterate & save control
save_every = 100
total_iters = 100

#-----added: only save for these P3 values ----
save_p3 = {-100000, -500000, -1000000, -2000000, -3000000}  # Set of P3 values to save

for p3 in range(-10000, -3000000 - 1, -1000):
    bc['outlet'].momentum.gauge_pressure = p3


#Initialize and solve
    filename_base = f"Mainflow_10mm_1.5mm_{p3/100000:+.0f}bar dP"

# ---- added: iterate in blocks and save every 50 ----

    for i in range(1, total_iters + 1, save_every):
          solver.settings.solution.run_calculation.iterate(iter_count=save_every)
          if p3 in save_p3:
              case_out = os.path.join(out_dir, f"{filename_base}_iter{i}.cas.h5")
              data_out = os.path.join(out_dir, f"{filename_base}_iter{i}.dat.h5")

              solver.settings.file.write(file_type="case", file_name=case_out)
              solver.settings.file.write(file_type="data", file_name=data_out)

solver.exit()
