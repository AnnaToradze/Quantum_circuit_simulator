import numpy as np
import time
import matplotlib.pyplot as plt
from python_simulator_from_scratch import QuantumState
from python_simulator_from_scratch import H
from qiskit import QuantumCircuit
from qiskit_comparison import simulate
#q=QuantumState(3)
#time1=time.perf_counter()
#q.apply_gate(H, targets=[0])
#time2=time.perf_counter()
#final_time=time2-time1
#print(final_time)
qubits=[]
final_times=[]
for i in range(2,11):
    measurement=[]
    for j in range(20):
     q=QuantumState(i)
     time1=time.perf_counter()
     q.apply_gate(H, targets=[0])
     time2=time.perf_counter()
     final_time=time2-time1
     measurement.append(final_time)
    average_time=np.mean(measurement)
    qubits.append(i)
    final_times.append(average_time)
    print(i,average_time)

#for Qiskit
qubits1=[]
final_times1=[]
for i in range(2,11):
    measurement1=[]
    for j in range(20):
     q=QuantumCircuit(i)
     q.h(0)
     time11=time.perf_counter()
     simulate(q)
     time22=time.perf_counter()
     final_time1=time22-time11
     measurement1.append(final_time1)
    average_time1=np.mean(measurement1)
    qubits1.append(i)
    final_times1.append(average_time1)
    print(i,average_time1)
plt.plot(qubits,final_times, marker="x", label="Our simulator")
plt.plot(qubits1,final_times1, marker="x", label="Qiskit")
plt.xlabel("number of qubits")
plt.ylabel("Average runtime(s)")
plt.title("Runtime vs number of qubits")
plt.legend()
plt.grid()
plt.show()

