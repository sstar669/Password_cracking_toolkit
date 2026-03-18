#!/usr/bin/env python3
# Hash Extraction Module

import os
import sys

class HashExtractor:
    def extract_linux_shadow(self, output_file='hashes/linux_hashes.txt'):
        '''Extract hashes from /etc/shadow (requires sudo)'''
        try:
            if os.geteuid() != 0:
                print('[!] This requires root privileges')
                print('[!] Run with: sudo python3 hash_extractor.py')
                return
            
            with open('/etc/shadow', 'r') as f:
                lines = f.readlines()
            
            hashes = []
            for line in lines:
                if line.strip() and not line.startswith('#'):
                    parts = line.split(':')
                    if len(parts) > 1 and parts[1]:
                        username = parts[0]
                        hash_value = parts[1]
                        if not hash_value.startswith(('!', '*')):
                            hashes.append(f'{username}:{hash_value}')
            
            with open(output_file, 'w') as f:
                for h in hashes:
                    f.write(h + '\n')
            
            print(f'[+] Extracted {len(hashes)} hashes')
            print(f'[+] Saved to: {output_file}')
            
        except PermissionError:
            print('[!] Permission denied. Run with sudo.')
        except Exception as e:
            print(f'[!] Error: {e}')
    
    def identify_hash_type(self, hash_string):
        '''Identify the hashing algorithm'''
        if hash_string.startswith('$6$'):
            return 'SHA-512'
        elif hash_string.startswith('$5$'):
            return 'SHA-256'
        elif hash_string.startswith('$1$'):
            return 'MD5'
        elif hash_string.startswith('$y$'):
            return 'yescrypt'
        else:
            return 'Unknown'

if __name__ == '__main__':
    extractor = HashExtractor()
    extractor.extract_linux_shadow()
