import numpy as np
import matplotlib.pyplot as plt
from python_simulator_from_scratch import QuantumState
from python_simulator_from_scratch import H
from qiskit import QuantumCircuit
from qiskit_comparison import simulate
#q=QuantumState(3)
#U=q._full_unitary_for_a_single_gate(H,0)
#actually applying a gate wouldn't change memory so don't have to do it--- doesnt change size ostate vector
#with this unction we can access matrix and measure its storage requirements
#print("State vector memory:", q.state.nbytes)
#print("Full matrix memory:", U.nbytes)
qubits=[]
state_memory=[]
matrix_memory=[]
for i in range(2,11):
    q=QuantumState(i)
    U=q._full_unitary_for_a_single_gate(H,0)
    qubits.append(i)
    state_memory.append(q.state.nbytes)
    matrix_memory.append(U.nbytes)
    print(i,q.state.nbytes,U.nbytes)
qiskit_memory=[]
for i in range(2,11):
    q=QuantumCircuit(i)
    q.h(0)
    state=simulate(q)
    qiskit_memory.append(state.nbytes)
    print(i,state.nbytes)
plt.plot(qubits,matrix_memory, marker="x", label="Our Full matrix simulator")
plt.plot(qubits, state_memory, marker="x", label="Our state vector")
plt.plot(qubits, qiskit_memory, marker="x", label="Qiskit state vector")
plt.xlabel("number of qubits")
plt.ylabel("memory required per array(bytes)")
plt.title("Memory vs number of qubits")
plt.legend()
plt.grid()
plt.show()