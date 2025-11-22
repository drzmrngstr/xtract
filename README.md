# XTRACT

![Python](https://img.shields.io/badge/Python-3.6%2B-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)
![FastQC](https://img.shields.io/badge/FastQC-Compatible-orange)

A lightweight Python tool that extracts **only the sequence strings** from the **Overrepresented Sequences** section of a FastQC report and outputs them as a FASTA file.

---

## ✨ Features
- Extracts **only sequences** (no counts, no percentages)
- Outputs FASTA format (`seq_1`, `seq_2`, ...)
- Works directly with **fastqc_data.txt**
- Zero dependencies — **pure Python**
- Designed for NGS QC automation pipelines

---

## 📦 Installation

Clone the repository:


git clone https://github.com/
drzmrngstr/xtract.git
cd xtract



---

## 📘 Usage

### 1. Run FastQC  
You will get an output folder like:                 

         SRRXXXXXX_fastqc.zip

### 2. Unzip the folder (if needed):


### 3. Locate **fastqc_data.txt** inside the folder:


### 4. Run XTRACT:

   <path>xtract.py folder/fastqc_data.txt output_sequences.fa


---

## 🧪 Example Output

**Input:** Overrepresented sequences in `fastqc_data.txt`

**Output FASTA:**

seq_1
ACGTACGTACGTACGT
seq_2
TTGGAACCTTGGAACC
seq_3
NNNNACGTNNNNACGT	




---

## ⚠️ Notes
- Recommended: move/copy `fastqc_data.txt` into a separate folder before running XTRACT.
- Currently supports **Overrepresented Sequences** only.  
- Adapter content extraction will be added in future versions.

---

## 📝 License
This project is licensed under the **MIT License** — see the `LICENSE` file for details.

---

## ⭐ Contribute
Pull requests are welcome!  
Future roadmap:
- Adapter sequence extraction  
- CSV/TSV output options  
- Multi-sample batch mode  
