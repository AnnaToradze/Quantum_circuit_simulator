import numpy as np # need to do matrix operation
class QuantumState: #define oyr class
    def __init__ (self, n_qubits=2): #runs when creating a new quentum state
        self.n=int(n_qubits) #stores the number of qubits
        self.dimension= 2**self.n #acounts that each qubut can be 0 or 1
        self.state=np.zeros(self.dimension, dtype=np.complex128) #creates statevector initialized with zeros, we account for complex states as well--quantum amplitudes are complex
        self.state[0]=1.0 
        #initializes a system with a 100% probability oF having all 0s
    def _full_unitary_for_a_single_gate(self, gate, target): #takes a 2 by 2 gate and applies it to 1 qubit
        #target qubit is a qubit that receives an operation!
        if gate.shape!=(2,2):
            raise ValueError #single qubit gate has to be 2x2 matrix
        U=1
        for i in reversed(range(self.n)): #loop through each qubit position
            #build the tensor product From the highest index qubit
            #qubit 0 is the least signicant bit
            if i==target: #identi target qubit which we want to apply the gate to
                mat=gate
            else:
                mat=np.eye(2, dtype=np.complex128) #identity matrix do nothing to this qubit
            U=np.kron(U,mat) #kroneker product build up tensor prodcut
            #apply this matrix to qubit i and tensor it with all the others
        return U
    def apply_gate(self, gate, targets):
        #apply gate to one or more quebits
        #gate numpy array shape (2,2) for single qubit gaters
        #target--- qubit indexes
        #this handles only single qubit gates, not more complex gates such as CNOT
        if len(targets)==1:
            U=self._full_unitary_for_a_single_gate(gate,targets[0])
            self.state=U @ self.state #matrix multiplication
        else:
             raise NotImplementedError
        #normalization to avoid errors
        #ensure sum squared amplitues=1
        norm=np.linalg.norm(self.state)
        if norm!=0:
            self.state /=norm
        #the norm measures the size or length of a quantum state (or operator)
        #normalization is the process of scaling that state so its norm equals 1
        #here and everywhere else in the code we are just double checking as unitary 
        #matrices should already preserve normalization
    def measure_qubit(self, qubit):
        #measure a single qubit 
        #measures a classical bit and collapses the state
        #compute probabilities of 0 or 1 state on the qubit
        dimension=self.dimension
        mask= 1 << qubit
        #shiFt the binary number 1 to the position oF the target qubit
        #creates a mask used to isolate that particular bit
        #The << operator is called a left bit shift. 
        #It moves binary digits to the left by a specified number of positions
        #2 examples to understand masking
        #For qubit 0 mask=1<<0 binary mask is 0001 and decimal value is 1
        #For qubit 2 mask=1<<2 ninary mask is 0100 and decimal value is 4
        prob0=0
        prob1=0
        #for each state we check does this state have target qubit as 0 or 1
        #j and mask checks this, then we add probability to total
        for j in range(dimension):
            if(j & mask) ==0:
                prob0+=abs(self.state[j])**2
            else:
                prob1+=abs(self.state[j])**2
        #normalization to avoid errors
        #ensure sum squared amplitues=1
        p0=prob0
        p1=prob1
        total=p0+p1
        if total <=0:
            raise RuntimeError
        p0/=total
        #quantum randomness when do we collapse the state
        #iF we pick 0 state gets collapsed 
        #we randomly sample the outcome
        #generate a random number between 0 and 1
        # iF its less then p0 then we measured 0 otherwise we measured 1
        outcome=np.random.rand()
        if(outcome<p0):
            for j in range(dimension):
                if(j & mask)!=0:
                    self.state[j]=0
                #0 out all states where qubit isn't 0
        #renormalize
            self.state/=np.linalg.norm(self.state)
            return 0
        #this is wave function collapse
        #now lets do the same but instead if we measured 1
        else:
            for j in range(dimension):
                if(j & mask)==0:
                    self.state[j]=0
                        #0 out all states where qubit is =0
            #renormalize
            self.state/=np.linalg.norm(self.state)
            return 1
    def measure_all(self):
         #measuring all qubits at once
         #calculate probability for each basis state
         #just the squared magnitude on each amplitude
         #normalize probabilities
         #randomly sample which basis state we collapse to weighted by the probabilities
         #convert index to binary string
         probs=np.abs(self.state)**2
         if probs.sum()<=0:
              raise RuntimeError
         probs/=probs.sum()
         j=np.random.choice(len(probs), p=probs)
         bitstring=format(j, '0{}b'.format(self.n))
         #here First we pad the result with leading zeros
         #then specify the total number of digits using self.n
         #Finally b represents numebr in binary
         self.state=np.zeros(self.dimension, dtype=np.complex128) #creates statevector initialized with zeros, we account for complex states as well--quantum amplitudes are complex
         self.state[j]=1.0 
         return bitstring #exampke if j=3 and n=2 we get 11 
         #state becomes all zeroes except the measured state

#Gate definitions
X=np.array([[0,1], [1,0]], dtype=np.complex128) #quantum not Flips 0 to 1 and vise versa
H=(1/np.sqrt(2)) * np.array([[1,1], [1,-1]], dtype=np.complex128) #creates superposyition with 1/sqrt(2)
Z=np.array([[1,0], [0,-1]], dtype=np.complex128) #adds a 180 degree phase to 1
S=np.array([[1,0], [0,1j]], dtype=np.complex128) #adds a 90 degree phase to 1
T=np.array([[1,0], [0,np.exp(1j*np.pi/4)]], dtype=np.complex128) #adds a 45 degree to 1
#create gate dictionary,connects gate names to their actual sue
Gates={
     "X":X,
     "H":H,
     "Z":Z,
     "S":S,
     "T":T
}
def Phase(phi):
    return np.array([[1,0], [0,np.exp(1j*phi)]], dtype=np.complex128)
        #can speciFy any phase angle phi, changes only the amplitude o |1>
def CNOT(n_qubits, control=0, target=1):
         #build a Full unitary for CNOT on an n-qubit system with given control/target
         #cintrolled not-- flips target if control variable=1
         #This implementation construncts the 2^n x 2^n matrix
         #create an empty matrix with right size
         #for each basis state i we extract the bits of the control and target qubits with bitshifting and masking
         #flip target qubit using XOR
         if n_qubits<2:
              raise ValueError
         dimension=2**n_qubits
         U=np.zeros((dimension, dimension), dtype=np.complex128)
         for i in range(dimension):
              #compute bit values
              contr_var=(i>>control) & 1
              # Shift the control bit to the rightmost position
              # Use bitwise AND with 1 to isolate it
              # contr_var is always either 0 or 1
              #example iF we have i=6 110 turns into 011 aFter shiing to the right
              #control variable becomes 1, then we apply and(6 still remains as 1)
              j=i
              if contr_var==1:
                   #flip target
                   j=i^(1<<target)
                   #iF the control cubit is 1 Flips the target bit
                   #Flips selected but only, otehrs unchanged
                   #j is the state index ater applying CNOT
              U[j,i]=1.0 #the matrix element-- i transForms to basis state j
              #here j is output basis state
              # i is input basis state
              #U[j,i]=1.0 maps the input state i to the output state j
         return U
def apply_cnot(state_obj, control, target):
         #apply CNOT with specied control and target on the given QuantumState
         #helper nction to apply CNOT 
    U=CNOT(state_obj.n, control=control, target=target)
    state_obj.state=U @ state_obj.state
    norm=np.linalg.norm(state_obj.state)
    if norm!=0:
        state_obj.state/=norm
def SWAP(n_qubits, qubit1, qubit2):
    #swap gate exhanges states oF 2 qubits. used For Fourier transForm later on
    #example (0,0) and (1,1) stay same (0,1) becomes (1,0) and (1,0) becomes (0,1)
     if n_qubits<2:
                   raise ValueError
    #construct an empty matrix
     dimension=2**n_qubits
     U=np.zeros((dimension, dimension), dtype=np.complex128)
     for i in range(dimension):
          bit1=(i>>qubit1) & 1
          bit2=(i>>qubit2) & 1
          #extract inFormation and AND with 1
          j=i
          if(bit1!=bit2):
               j=j^(1<<qubit1)
               #doing XOR
            #example- we have 110 and want to swap q0 with q2 and make it 011
            #First we extract inrFormation -- 110 stays 110 shiFted by 0 positions and with 001 become 0
            #bit1=0; then bit2-- 110 becomes 001, 001 and 001 give 1
            #now to actually swap it 1<<0 becomes 001 
            #j=i=6=110 110^001 is 111 111- 1+2+4=7 j=7
               j=j^(1<<qubit2)
               #1<<qubit 2 1<<2 100
               #100 or 111 is 011 is 1+2=3 
               #i still same i=3 j=6
          U[j,i]=1.0
          #U[3,6]=1.0 means j=011 i=110 (switched)
          #we put it equal to 1 so that 011's amplitude gets exchanged with 110's amplitude
     return U
def apply_swap(state_obj, qubit1,qubit2):
     U=SWAP(state_obj.n, qubit1, qubit2)
     state_obj.state=U @ state_obj.state
     norm=np.linalg.norm(state_obj.state)
     if norm!=0:
         state_obj.state/=norm
#toFFoli gate, almost same as CNOT except 2 control 1 target
def Toffoli(n_qubits, control1=0,control2=1, target=2):
         if n_qubits<3:
              raise ValueError
         dimension=2**n_qubits
         U=np.zeros((dimension, dimension), dtype=np.complex128)
         for i in range(dimension):
              contr_var1=(i>>control1) & 1
              contr_var2=(i>>control2) & 1
              # Shift the control bit to the rightmost position
              # Use bitwise AND with 1 to isolate it
              # contr_var is always either 0 or 1
              j=i
              if (contr_var1 & contr_var2)==1:
                   #flip target
                   j=i^(1<<target)
                   #iF both control variables are 1 target gets Flipped
              U[j,i]=1.0 #the matrix element-- i transForms to basis state j
              #here j is output basis state
              # i is input basis state
              #U[j,i]=1.0 maps the input state i to the output state j
         return U
def apply_toffoli(state_obj, control1,control2, target):
         #apply toFFoli with specied control and target on the given QuantumState
         #helper nction to apply ToFFOLu
    U=Toffoli(state_obj.n, control1,control2, target)
    state_obj.state=U @ state_obj.state
    norm=np.linalg.norm(state_obj.state)
    if norm!=0:
        state_obj.state/=norm
#controlled phase gate
#applies phase shiFt inly when both control and target bits=1
#angle ocomplex amplitude changes, not its magnitude
def controlled_phase(n_qubits,control, target, phi):
     if n_qubits<2:
          raise ValueError
     dimension=2**n_qubits
     U=np.zeros((dimension, dimension), dtype=np.complex128)
     for i in range(dimension):
            contr=(i>>control) & 1
            targ=(i>>target) & 1
            if(contr & targ)==1:
              U[i,i]=np.exp(1j*phi)
            else:
             U[i,i]=1.0
     return U
def apply_controlled_phase(state_obj,control, target, phi):
     U=controlled_phase(state_obj.n, control, target, phi)
     state_obj.state=U @ state_obj.state
     norm=np.linalg.norm(state_obj.state)
     if norm!=0:
            state_obj.state/=norm
def initialize_circuit(state_obj, circuit):
     for gate_name,targets, params in circuit:
          if(gate_name in Gates):
               state_obj.apply_gate(Gates[gate_name],targets)
          elif(gate_name=="CNOT"):
               apply_cnot(state_obj, targets[0],targets[1])
          elif(gate_name=="Toffoli"):
               apply_toffoli(state_obj, targets[0],targets[1],targets[2])
          elif(gate_name=="SWAP"):
                apply_swap(state_obj, targets[0],targets[1])
          elif(gate_name=="ControlledPhase"):
                apply_controlled_phase(state_obj, targets[0],targets[1],params[0])
          elif(gate_name=="Phase"):
               state_obj.apply_gate(Phase(params[0]), targets)
def QFT(n_qubits):
     circuit=[]
     #start with highest index qubit and move backwards
     for target in reversed(range(n_qubits)):
          #apply hadamart to target qubit
          circuit.append(("H",[target],[]))
          #loop through all qubits with index that's below the Hadamard qubit index
          for control in reversed(range(target)):
           phi=np.pi/(2**(target-control)) #phase angle depends on the distance between 2 qubits
           #greater distance smaller phase rotation
           circuit.append(("ControlledPhase",[control,target],[phi]))
    #only loop though halF the qubits to avoid swapping twice
     for i in range(int(n_qubits/2)):
          #exhange edge match qubits
          circuit.append(("SWAP",[i, n_qubits-i-1],[]))
     return circuit
def verify_res(real, ours, circ):
     max_error=np.max(np.abs(real-ours)) #calculates maximum error
     if max_error>=1e-10:
          print("test failed for:", circ)
          print("max_error was equal to", max_error)
     else:
               print("test passed for:", circ)
               print("max_error was equal to", max_error)
                                   
if __name__=="__main__":
        #simulate GHZ circuit
        q=QuantumState(3)
        circuit=[
            ("H", [0], []),
            ("CNOT", [0, 1], []),
            ("CNOT", [1, 2], [])
        ]
        initialize_circuit(q,circuit)
        print("GHZ circuit")
        for j,amp in enumerate(q.state): #returns both index and a value in an array, amp is amplitude here
            basis=format(j,'0{}b'.format(q.n))
            print(f"|{basis}>:amplitude={amp:.4f},prob={abs(amp)**2:.4f}")
        print("\n")
        #simulate arithmatuc halF adder
        #A half adder adds two single binary digits, A and B, and produces two outputs
        #sum is the result binary addition
        #carry indicates whether aer addition a number carries onto next position
        q2=QuantumState(3)
        circuit2=[
                ("X", [0], []),
                ("X", [1], []),
                ("Toffoli", [0, 1, 2], []),
                ("CNOT", [0, 1], [])
            ]
        initialize_circuit(q2,circuit2)
        print("Arithmatic HalF adder")
        for j,amp in enumerate(q2.state): #returns both index and a value in an array, amp is amplitude here
                basis=format(j,'0{}b'.format(q2.n))
                print(f"|{basis}>:amplitude={amp:.4f},prob={abs(amp)**2:.4f}")
        print("\n")
        #2 qubit Quantum Fourier TransForm
        q3=QuantumState(2)
        circuit3=[
            ("X", [0], []),
            ("H", [1], []),
            ("ControlledPhase", [0, 1], [np.pi/2]),
            ("H", [0], []),
            ("SWAP", [0, 1], [])
                ]
        initialize_circuit(q3,circuit3)
        print("Quantum Fourier TransForm")
        for j,amp in enumerate(q3.state): #returns both index and a value in an array, amp is amplitude here
                basis=format(j,'0{}b'.format(q3.n))
                print(f"|{basis}>:amplitude={amp:.4f},prob={abs(amp)**2:.4f}")
        print("\n")
        q4=QuantumState(3)
        q4.apply_gate(X,targets=[0])
        circuit4=QFT(q4.n)
        initialize_circuit(q4,circuit4)
        print("General QFT:")
        for j,amp in enumerate(q4.state): #returns both index and a value in an array, amp is amplitude here
                    basis=format(j,'0{}b'.format(q4.n))
                    print(f"|{basis}>:amplitude={amp:.4f},prob={abs(amp)**2:.4f}")
        print("\n")
        q5=QuantumState(2)
        circuit5=[("H",[0],[]), ("CNOT",[0,1],[])]

        initialize_circuit(q5,circuit5)
        print("BELL:")
        for j,amp in enumerate(q5.state): #returns both index and a value in an array, amp is amplitude here
                    basis=format(j,'0{}b'.format(q5.n))
                    print(f"|{basis}>:amplitude={amp:.4f},prob={abs(amp)**2:.4f}")
        
        print("\n")
        print("\n")
        expected_ghz=(1/np.sqrt(2))*np.array([1,0,0,0,0,0,0,1], dtype=np.complex128)
        verify_res(expected_ghz, q.state, "GHZ")

        print("\n")
        print("\n")
        expected_adder=np.array([0,0,0,0,0,1,0,0], dtype=np.complex128)
        verify_res(expected_adder, q2.state, "HalF adder")

        print("\n")
        print("\n")
        expected_QFT=(1/2)*np.array([1,1j,-1,-1j], dtype=np.complex128)
        verify_res(expected_QFT, q3.state, "2 bit QFT")

        print("\n")
        print("\n")
        expected_general_QFT=np.array([1/np.sqrt(8),0.25+0.25j,1j/np.sqrt(8),-0.25+0.25j,-1/np.sqrt(8),-0.25-0.25j,-1j/np.sqrt(8),0.25-0.25j], dtype=np.complex128)
        verify_res(expected_general_QFT, q4.state, "general QFT")

        print("\n")
        print("\n")
        expected_bell=(1/np.sqrt(2))*np.array([1,0,0,1], dtype=np.complex128)
        verify_res(expected_bell, q5.state, "BELL")

 #q.apply_gate(H, targets=[0])
 #apply_cnot(q, control=0, target=1)
     #creted entagelement
 #print("State vector:")
 #for j,amp in enumerate(q.state): #returns both index and a value in an array, amp is amplitude here
          #basis=format(j,'0{}b'.format(q.n))
          #print(f"|{basis}>:amplitude={amp:.4f},prob={abs(amp)**2:.4f}")
    #measure both qubits
 #bitstring=q.measure_all()
 #print("Measured state:", bitstring)
 #print(SWAP(2, 0, 1))
 #print("\n")
 #print(Toffoli(3, 0, 1,2))
 #print("\n")
 #q1=QuantumState(3)
 #q1.apply_gate(X,targets=[0])
 #q1.apply_gate(X,targets=[1])
 #print("beFore ToFFOli", q1.state)
 #apply_toffoli(q1,0,1,2)
 #print("aFter ToFFOli", q1.state)
 #print("\n")
 #print(controlled_phase(2,0,1,np.pi/2))
 #q2=QuantumState(2)
 #q2.apply_gate(H,targets=[0])
 #apply_cnot(q2,0,1)
 #print("beFore controlled phase", q2.state)
 #apply_controlled_phase(q2,0,1,np.pi/2)
 #print("aFter controlled phase", q2.state)







    
        



        



    

