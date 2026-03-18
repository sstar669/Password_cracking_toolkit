#!/usr/bin/env python3
# Main Password Cracking Suite Orchestrator

import os
import sys
from datetime import datetime

def print_banner():
    print('='*60)
    print('  PASSWORD CRACKING & CREDENTIAL ATTACK SUITE')
    print('='*60)
    print()

def show_menu():
    print('\nSelect Operation:')
    print('[1] Generate Dictionary')
    print('[2] Extract Password Hashes')
    print('[3] Run Brute-Force Simulation')
    print('[4] Analyze Password Strength')
    print('[5] Generate Full Report')
    print('[0] Exit')
    print()

def generate_report():
    '''Generate comprehensive security audit report'''
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    report_file = f'reports/audit_report_{timestamp}.txt'
    
    with open(report_file, 'w') as f:
        f.write('PASSWORD SECURITY AUDIT REPORT\n')
        f.write('='*60 + '\n')
        f.write(f'Generated: {datetime.now()}\n\n')
        
        f.write('EXECUTIVE SUMMARY\n')
        f.write('-'*60 + '\n')
        f.write('This audit assessed password security using:\n')
        f.write('• Dictionary attack simulation\n')
        f.write('• Brute-force resistance testing\n')
        f.write('• Password strength analysis\n\n')
        
        f.write('RECOMMENDATIONS\n')
        f.write('-'*60 + '\n')
        f.write('1. Enforce minimum 12-character passwords\n')
        f.write('2. Require complexity (upper, lower, numbers, symbols)\n')
        f.write('3. Implement multi-factor authentication\n')
        f.write('4. Use password managers\n')
        f.write('5. Regular password rotation (90 days)\n')
        f.write('6. Monitor for breached credentials\n\n')
    
    print(f'[+] Report generated: {report_file}')

def main():
    print_banner()
    
    while True:
        show_menu()
        choice = input('Enter choice: ').strip()
        
        if choice == '1':
            os.system('python3 dictionary_generator.py')
        elif choice == '2':
            os.system('sudo python3 hash_extractor.py')
        elif choice == '3':
            os.system('python3 bruteforce_simulator.py')
        elif choice == '4':
            os.system('python3 password_analyzer.py')
        elif choice == '5':
            generate_report()
        elif choice == '0':
            print('Exiting...')
            break
        else:
            print('[!] Invalid choice')

if __name__ == '__main__':
    main()

from datetime import datetime

def print_banner():
    print('='*60)
    print('  PASSWORD CRACKING & CREDENTIAL ATTACK SUITE')
    print('='*60)
    print()

def show_menu():
    print('\nSelect Operation:')
    print('[1] Generate Dictionary')
    print('[2] Extract Password Hashes')
    print('[3] Run Brute-Force Simulation')
    print('[4] Analyze Password Strength')
    print('[5] Generate Full Report')
    print('[0] Exit')
    print()

def generate_report():
    '''Generate comprehensive security audit report'''
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    report_file = f'reports/audit_report_{timestamp}.txt'
    
    with open(report_file, 'w') as f:
        f.write('PASSWORD SECURITY AUDIT REPORT\n')
        f.write('='*60 + '\n')
        f.write(f'Generated: {datetime.now()}\n\n')
        
        f.write('EXECUTIVE SUMMARY\n')
        f.write('-'*60 + '\n')
        f.write('This audit assessed password security using:\n')
        f.write('• Dictionary attack simulation\n')
        f.write('• Brute-force resistance testing\n')
        f.write('• Password strength analysis\n\n')
        
        f.write('RECOMMENDATIONS\n')
        f.write('-'*60 + '\n')
        f.write('1. Enforce minimum 12-character passwords\n')
        f.write('2. Require complexity (upper, lower, numbers, symbols)\n')
        f.write('3. Implement multi-factor authentication\n')
        f.write('4. Use password managers\n')
        f.write('5. Regular password rotation (90 days)\n')
        f.write('6. Monitor for breached credentials\n\n')
    
    print(f'[+] Report generated: {report_file}')

def main():
    print_banner()
    
    while True:
        show_menu()
        choice = input('Enter choice: ').strip()
        
        if choice == '1':
            os.system('python3 dictionary_generator.py')
        elif choice == '2':
            os.system('sudo python3 hash_extractor.py')
        elif choice == '3':
            os.system('python3 bruteforce_simulator.py')
        elif choice == '4':
            os.system('python3 password_analyzer.py')
        elif choice == '5':
            generate_report()
        elif choice == '0':
            print('Exiting...')
            break
        else:
            print('[!] Invalid choice')

if __name__ == '__main__':
    main()

