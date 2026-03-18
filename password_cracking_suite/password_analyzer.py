#!/usr/bin/env python3
# Password Strength Analyzer

import math
import re

class PasswordAnalyzer:
    def __init__(self):
        self.common_passwords = [
            'password', '123456', 'qwerty', 'admin', 'letmein'
        ]
    
    def calculate_entropy(self, password):
        '''Calculate password entropy (bits)'''
        charset_size = 0
        
        if re.search(r'[a-z]', password):
            charset_size += 26
        if re.search(r'[A-Z]', password):
            charset_size += 26
        if re.search(r'[0-9]', password):
            charset_size += 10
        if re.search(r'[^a-zA-Z0-9]', password):
            charset_size += 32
        
        if charset_size == 0:
            return 0
        
        entropy = len(password) * math.log2(charset_size)
        return entropy
    
    def analyze_password(self, password):
        '''Comprehensive password analysis'''
        score = 0
        feedback = []
        
        # Length check
        length = len(password)
        if length >= 12:
            score += 2
            feedback.append('✓ Good length (12+ chars)')
        elif length >= 8:
            score += 1
            feedback.append('⚠ Acceptable length (8-11 chars)')
        else:
            feedback.append('✗ Too short (minimum 8 chars)')
        
        # Character variety
        if re.search(r'[a-z]', password):
            score += 1
            feedback.append('✓ Contains lowercase')
        if re.search(r'[A-Z]', password):
            score += 1
            feedback.append('✓ Contains uppercase')
        if re.search(r'[0-9]', password):
            score += 1
            feedback.append('✓ Contains numbers')
        if re.search(r'[^a-zA-Z0-9]', password):
            score += 1
            feedback.append('✓ Contains special characters')
        
        # Common password check
        if password.lower() in self.common_passwords:
            score = 0
            feedback.append('✗ CRITICAL: Common password!')
        
        # Calculate entropy
        entropy = self.calculate_entropy(password)
        
        # Determine strength
        if score >= 6:
            strength = 'STRONG'
        elif score >= 4:
            strength = 'MODERATE'
        else:
            strength = 'WEAK'
        
        return {
            'password': password,
            'strength': strength,
            'score': score,
            'entropy': entropy,
            'feedback': feedback
        }
    
    def batch_analyze(self, passwords_file, output_file):
        '''Analyze multiple passwords from file'''
        with open(passwords_file, 'r') as f:
            passwords = [line.strip() for line in f.readlines()]
        
        results = []
        for pwd in passwords:
            if pwd:
                results.append(self.analyze_password(pwd))
        
        # Save results
        with open(output_file, 'w') as f:
            f.write('Password Strength Analysis Report\n')
            f.write('='*60 + '\n\n')
            
            for result in results:
                f.write(f"Password: {result['password']}\n")
                f.write(f"Strength: {result['strength']}\n")
                f.write(f"Score: {result['score']}/8\n")
                f.write(f"Entropy: {result['entropy']:.2f} bits\n")
                f.write('Feedback:\n')
                for item in result['feedback']:
                    f.write(f'  {item}\n')
                f.write('\n' + '-'*60 + '\n\n')
        
        print(f'[+] Analysis complete. Results saved to {output_file}')

if __name__ == '__main__':
    analyzer = PasswordAnalyzer()
    
    # Interactive mode
    while True:
        pwd = input('Enter password to analyze (or "quit"): ')
        if pwd.lower() == 'quit':
            break
        
        result = analyzer.analyze_password(pwd)
        print(f"\nStrength: {result['strength']}")
        print(f"Score: {result['score']}/8")
        print(f"Entropy: {result['entropy']:.2f} bits")
        print('Feedback:')
        for item in result['feedback']:
            print(f'  {item}')
        print()
