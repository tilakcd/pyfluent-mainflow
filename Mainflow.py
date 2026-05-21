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
bc['inlet'].thermal.total_temperature = 394.15
bc['outlet'].momentum.gauge_pressure = 0
bc['outlet'].thermal.backflow_total_temperature = 394.15

# Initialize ONCE (warm-start thereafter)
solver.settings.solution.initialization.hybrid_initialize()

# Iterate & save control
save_every = 1000
total_iters = 1000

for p3 in [-100000, -200000]:
     bc['outlet'].momentum.gauge_pressure = p3

#Initialize and solve
     filename_base = f"Mainflow_10mm_1.5mm_P3_{p3/100000:+.0f}bar"

# ---- added: iterate in blocks and save every 50 ----

     for i in range(1, total_iters + 1, save_every):
          solver.settings.solution.run_calculation.iterate(iter_count=save_every)

          case_out = os.path.join(out_dir, f"{filename_base}_iter{i}.cas.h5")
          data_out = os.path.join(out_dir, f"{filename_base}_iter{i}.dat.h5")

          solver.settings.file.write(file_type="case", file_name=case_out)
          solver.settings.file.write(file_type="data", file_name=data_out)

solver.exit()
