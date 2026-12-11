import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from python_simulator_from_scratch import QuantumState
from python_simulator_from_scratch import initialize_circuit
from python_simulator_from_scratch import verify_res
from python_simulator_from_scratch import QFT
from python_simulator_from_scratch import X
def GHZ(n):
    q=QuantumCircuit(n)
    q.h(0)
    for i in range(n-1):
       q.cx(i,i+1)
    return q
def Half_adder():
    q=QuantumCircuit(3)
    q.x(0)
    q.x(1)
    q.ccx(0,1,2)
    q.cx(0,1)
    return q
def two_qubit_QFT():
    q=QuantumCircuit(2)
    q.x(0)
    q.h(1)
    q.cp(np.pi/2, 0, 1)
    q.h(0)
    q.swap(0,1)
    return q
def all_qubit_QFT(n):
    q=QuantumCircuit(n)
    q.x(0)
    for i in reversed(range(n)):
        q.h(i)
        for j in reversed(range(i)):
           phase=np.pi/(2**(i-j))
           q.cp(phase,j,i)
    for i in range(int(n/2)):
     q.swap(i,n-i-1)
    return q
def Bell():
    q=QuantumCircuit(2)
    q.h(0)
    q.cx(0,1)
    return q
def simulate(circuit):
   st=Statevector.from_instruction(circuit)
   return st.data

if __name__=="__main__":
   print("\n")
   ghz=simulate(GHZ(3))
   print(ghz)
   q=QuantumState(3)
   circuit=[
               ("H", [0], []),
               ("CNOT", [0, 1], []),
               ("CNOT", [1, 2], [])
           ]
   initialize_circuit(q,circuit)
   verify_res(ghz, q.state, "GHZ comparsion")
   print("\n")
   adder=simulate(Half_adder())
   print(adder)
   q2=QuantumState(3)
   circuit2=[
                   ("X", [0], []),
                   ("X", [1], []),
                   ("Toffoli", [0, 1, 2], []),
                   ("CNOT", [0, 1], [])
               ]
   initialize_circuit(q2,circuit2)
   verify_res(adder, q2.state, "HalF adder comparsion")
   print("\n")
   adder=simulate(Half_adder())
   print(adder)
   q2=QuantumState(3)
   circuit2=[
                      ("X", [0], []),
                      ("X", [1], []),
                      ("Toffoli", [0, 1, 2], []),
                      ("CNOT", [0, 1], [])
                  ]
   initialize_circuit(q2,circuit2)
   verify_res(adder, q2.state, "HalF adder comparsion")
   print("\n")

   qft_two_bit=simulate(two_qubit_QFT())
   print(qft_two_bit)
   q3=QuantumState(2)
   circuit3=[
               ("X", [0], []),
               ("H", [1], []),
               ("ControlledPhase", [0, 1], [np.pi/2]),
               ("H", [0], []),
               ("SWAP", [0, 1], [])
                   ]
   initialize_circuit(q3,circuit3)
   verify_res(qft_two_bit, q3.state, "QFT 2 bit comparsion")
   

   print("\n")
   
   qft_general=simulate(all_qubit_QFT(3))
   print(qft_general)
   q4=QuantumState(3)
   q4.apply_gate(X,targets=[0])
   circuit4=QFT(q4.n)
   initialize_circuit(q4,circuit4)
   verify_res(qft_general, q4.state, "QFT general bit comparsion")
   print("\n")
   bell=simulate(Bell())
   print(bell)
   q5=QuantumState(2)
   circuit5=[("H",[0],[]), ("CNOT",[0,1],[])]
   initialize_circuit(q5,circuit5)
   verify_res(bell, q5.state, "Bell comparsion")