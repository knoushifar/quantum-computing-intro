# Quantum Computing & Information Theory

##  Overview

This repository contains a presentation and supplementary materials on the fundamentals of **Quantum Computing** and **Quantum Information Theory**.

The project explores key concepts such as **superposition**, **entanglement**, and how quantum systems differ from classical computing models. It also highlights real-world applications in areas like cryptography, healthcare, and finance.

---

##  Topics Covered

* Classical vs Quantum Computing
* Qubits and Superposition
* Quantum Entanglement
* Quantum Cryptography
* Pure vs Mixed States
* Real-world Applications:

  * Healthcare (drug discovery, genomics)
  * Finance (risk analysis, optimization)

---

##  Project Structure

```
quantum-computing-intro/
│── README.md
│── presentation/
│   └── quantum_computing.pdf
│── demo/
│   └── bell_state.py
│── requirements.txt
```

---

##  Quantum Demo (Qiskit)

This project includes a simple quantum circuit example using **Qiskit**.

The demo creates a **Bell State**, demonstrating quantum entanglement between two qubits.

---

##  How to Run the Demo

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the script

```bash
python demo/bell_state.py
```

---

##  Expected Output

The output will show measurement results similar to:

```
{'00': ~50%, '11': ~50%}
```

This demonstrates entanglement — both qubits collapse to the same value.

---

##  Key Takeaways

* Quantum computers use **qubits**, not classical bits
* Superposition allows multiple states simultaneously
* Entanglement creates strong correlations between particles
* Quantum computing enables new approaches to complex problems

---

##  Presentation

The full presentation is available in:

```
presentation/quantum_computing.pdf
```

---

##  Technologies Used

* Python
* Qiskit

---

##  References

* https://www.techtarget.com/
* https://physics.stackexchange.com/

---

##  Future Improvements

* Add more quantum algorithms (Grover, Shor)
* Interactive visualizations
* Jupyter notebook version

---

