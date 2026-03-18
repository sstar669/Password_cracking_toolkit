# Password Cracking Toolkit — Project Documentation

Repository: https://github.com/sstar669/Password_cracking_toolkit
 
Documentation and Video: https://drive.google.com/drive/folders/1JlAJV6wkgJDZaR_aq2HyrjtvxRh0A6fw?usp=drive_link

Purpose: A defensive and educational password security auditing toolkit built for ethical environments to evaluate password strength, generate dictionaries, extract hashes, simulate brute‑force attacks, and analyze password vulnerabilities. 
GitHub

## 1. Overview

This toolkit is a modular Python‑based suite designed to assist cybersecurity professionals and system administrators in assessing password security. It includes modules for generating custom password wordlists, extracting password hashes from Linux systems, simulating cracking attacks, and analyzing password strength—all intended for authorized security audits and learning purposes.

## 2. Working Dictionary Generator
### Module Path

password_cracking_suite/dictionary_generator.py 


## Purpose

Creates wordlists to support dictionary‑based cracking and password security testing.

## Features

Generates a basic common password list from a curated list.

Produces mutated variants (uppercase, capitalized, leet‑speak, appended numbers/symbols) for enhanced coverage.

### Example Usage
#### Generate a basic dictionary
python3 password_cracking_suite/dictionary_generator.py

/# Output files are written under:
/# dictionaries/basic_dict.txt
/# dictionaries/mutated_dict.txt

### Expected Output

A text file with one password per line.

Mutated lists with variations of common passwords to increase attack surface for testing. 
GitHub

## 3. Hash Extraction Demonstration
Module Path

password_cracking_suite/hash_extractor.py 
GitHub

### Purpose

Extracts and identifies password hashes for cracking or audit.

Linux Shadow Extraction
extractor = HashExtractor()
extractor.extract_linux_shadow('hashes/linux_hashes.txt')


This reads /etc/shadow, parses valid hashed credentials, and saves them to the specified output file (requires appropriate permissions). 
GitHub

### Hash Identification

The module infers the algorithm from prefix identifiers:

### Prefix	Algorithm
$6$	SHA‑512
$5$	SHA‑256
$1$	MD5
Other	Unknown

## 4. Brute‑Force Simulation Results
### Module Path

password_cracking_suite/bruteforce_simulator.py 
GitHub

### Overview

Performs dictionary attacks against extracted hashes and estimates brute‑force cracking effort.

Dictionary Attack Example
cracker = BruteForceCracker()
cracker.dictionary_attack(
    'hashes/linux_hashes.txt',
    'dictionaries/mutated_dict.txt',
    'results/crack_results.txt'
)


### Results include:

Total attempts

Time elapsed to test all passwords

Cracked password count and success rate 
GitHub

Brute‑Force Time Estimation

The simulator estimates cracking time for given settings:

cracker.estimate_crack_time("SHA‑256", 8, 94)


Output is presented in seconds/minutes/hours/days/years depending on keyspace complexity. 
GitHub

Sample Result File

The output file results/crack_results.txt contains performance metrics and cracked entries.

## 5. Password Strength Analysis Output
### Module Path

password_cracking_suite/password_analyzer.py 
GitHub

Purpose

Analyzes password strings to assess:

Entropy

Character set coverage

Weak patterns (e.g., sequences or common substrings)

### Example Usage
python3 password_cracking_suite/password_analyzer.py --password 'P@ssw0rd!'


The module evaluates score and provides:

Entropy estimate

Length assessment

Suggestions for improvement based on character diversity 
GitHub

Analysis Output (Example)

Length: 9

Upper + lower case: ✓

Symbol inclusion: ✓

Numeric inclusion: ✓

Estimated entropy: 52 bits

Verdict: Moderate strength (recommend > 60 bits) 
GitHub

## 6. Complete Security Audit Report
### Purpose

Consolidate dictionary generation, hash extraction, cracking results, and strength analysis into a comprehensive audit.

### Audit Workflow

Generate Dictionaries

Produce multiple wordlist variants for attack diversity. 
GitHub

### Extract Hashes

Gather target hashes from systems under authorized testing. 
GitHub

### Run Simulations

Perform dictionary and simulated brute‑force attacks.

Record performance metrics and cracked credentials. 
GitHub

### Strength Evaluation

Analyze known password candidates for security recommendations. 
GitHub

### Output Summary Sections

The final audit report should include:

#### 6.1 Dictionary Summary
File	Count	Mutation Type
basic_dict.txt	16	Base words
mutated_dict.txt	~150+	Leet & appended variations
#### 6.2 Hash Extraction Metrics
Source	Extracted Count	Common Algorithms
/etc/shadow	N	SHA‑512, SHA‑256, MD5
#### 6.3 Cracking Results

Total Hashes Tested: N

Passwords Cracked: M

Success Rate: (M/N)%

Elapsed Time: X seconds
(Metrics derived from results saved in results/crack_results.txt) 
GitHub

#### 6.4 Strength Scores

List each tested password with:

Entropy estimate

Weakness flags

Recommended improvements 
GitHub

## 7. Ethical and Usage Notes

This toolkit is designed strictly for authorized security testing and learning.

Do not use against systems you do not own or have explicit permission to audit.
