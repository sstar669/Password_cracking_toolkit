#!/usr/bin/env python3
# Dictionary Generator for Password Security Testing

import itertools
import sys

class DictionaryGenerator:
    def __init__(self):
        self.common_passwords = [
            'password', '123456', 'password123', 'admin',
            'letmein', 'welcome', 'monkey', 'dragon',
            'master', 'sunshine', 'princess', 'qwerty',
            'starwars', 'shadow', 'football', 'iloveyou'
        ]
        
    def generate_basic_dictionary(self, output_file):
        '''Generate basic common passwords'''
        with open(output_file, 'w') as f:
            for pwd in self.common_passwords:
                f.write(pwd + '\n')
        print(f'[+] Basic dictionary created: {output_file}')
    
    def generate_mutations(self, output_file):
        '''Generate password mutations (leet speak, numbers)'''
        mutations = []
        
        for pwd in self.common_passwords:
            # Original
            mutations.append(pwd)
            # Uppercase
            mutations.append(pwd.upper())
            # Capitalize
            mutations.append(pwd.capitalize())
            # Add numbers
            for num in ['1', '123', '2024', '!']:
                mutations.append(pwd + num)
            # Leet speak
            leet = pwd.replace('a','4').replace('e','3')
            leet = leet.replace('i','1').replace('o','0')
            mutations.append(leet)
        
        with open(output_file, 'w') as f:
            for pwd in set(mutations):
                f.write(pwd + '\n')
        
        print(f'[+] Mutated dictionary created: {output_file}')
        print(f'[+] Total passwords: {len(set(mutations))}')

if __name__ == '__main__':
    gen = DictionaryGenerator()
    gen.generate_basic_dictionary('dictionaries/basic_dict.txt')
    gen.generate_mutations('dictionaries/mutated_dict.txt')
