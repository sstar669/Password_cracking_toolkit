#!/usr/bin/env python3
# Brute-Force Password Simulator (Updated for Python 3.13+)

import hashlib
import time
from passlib.hash import sha512_crypt, sha256_crypt, md5_crypt

class BruteForceCracker:
    def __init__(self):
        self.attempts = 0
        self.cracked = []
    
    def dictionary_attack(self, hash_file, dict_file, output_file):
        '''Perform dictionary attack on hashes'''
        print('[*] Starting dictionary attack...')
        start_time = time.time()
        
        # Load hashes
        with open(hash_file, 'r') as f:
            target_hashes = [line.strip() for line in f.readlines()]
        
        # Load dictionary
        with open(dict_file, 'r') as f:
            passwords = [line.strip() for line in f.readlines()]
        
        print(f'[*] Loaded {len(target_hashes)} hashes')
        print(f'[*] Testing {len(passwords)} passwords')
        
        results = []
        
        for target in target_hashes:
            if ':' in target:
                username, hash_value = target.split(':', 1)
            else:
                username = 'unknown'
                hash_value = target
            
            print(f'[*] Attempting to crack: {username}')
            
            for password in passwords:
                self.attempts += 1
                
                # Try to crack (simplified for demo)
                if self.test_password(password, hash_value):
                    result = f'[+] CRACKED: {username}:{password}'
                    print(result)
                    results.append(result)
                    self.cracked.append({'username': username, 'password': password})
                    break
            else:
                print(f'[-] Failed to crack: {username}')
        
        elapsed = time.time() - start_time
        
        # Save results
        with open(output_file, 'w') as f:
            f.write('Dictionary Attack Results\n')
            f.write('='*50 + '\n')
            f.write(f'Total attempts: {self.attempts}\n')
            f.write(f'Time elapsed: {elapsed:.2f} seconds\n')
            f.write(f'Cracked: {len(results)}/{len(target_hashes)}\n')
            f.write(f'Success rate: {len(results)/len(target_hashes)*100:.1f}%\n\n')
            
            if results:
                f.write('Cracked Passwords:\n')
                f.write('-'*50 + '\n')
                for r in results:
                    f.write(r + '\n')
            else:
                f.write('No passwords cracked.\n')
        
        print(f'\n[*] Attack completed in {elapsed:.2f} seconds')
        print(f'[*] Cracked {len(results)}/{len(target_hashes)} passwords')
        print(f'[*] Results saved to: {output_file}')
    
    def test_password(self, password, hash_value):
        '''Test if password matches hash'''
        try:
            # For SHA-512 hashes (Linux default)
            if hash_value.startswith('$6$'):
                return sha512_crypt.verify(password, hash_value)
            
            # For SHA-256 hashes
            elif hash_value.startswith('$5$'):
                return sha256_crypt.verify(password, hash_value)
            
            # For MD5 hashes
            elif hash_value.startswith('$1$'):
                return md5_crypt.verify(password, hash_value)
            
            # For simple MD5 (no salt - for demo/testing only)
            else:
                test_hash = hashlib.md5(password.encode()).hexdigest()
                return test_hash == hash_value
                
        except Exception as e:
            return False
    
    def estimate_crack_time(self, hash_type, password_length, charset_size):
        '''Estimate time to crack password by brute force'''
        # Average attempts per second (conservative estimate)
        attempts_per_sec = {
            'MD5': 1000000,      # 1 million/sec (fast)
            'SHA-256': 500000,   # 500k/sec
            'SHA-512': 100000,   # 100k/sec (slower due to complexity)
        }
        
        total_combinations = charset_size ** password_length
        rate = attempts_per_sec.get(hash_type, 100000)
        
        seconds = total_combinations / rate
        
        if seconds < 60:
            return f"{seconds:.2f} seconds"
        elif seconds < 3600:
            return f"{seconds/60:.2f} minutes"
        elif seconds < 86400:
            return f"{seconds/3600:.2f} hours"
        elif seconds < 31536000:
            return f"{seconds/86400:.2f} days"
        else:
            return f"{seconds/31536000:.2f} years"

if __name__ == '__main__':
    cracker = BruteForceCracker()
    
    # Example: Show crack time estimates
    print('\n' + '='*60)
    print('PASSWORD CRACKING TIME ESTIMATES')
    print('='*60)
    print('\nFor 8-character password (lowercase only, 26 chars):')
    print(f'  MD5:     {cracker.estimate_crack_time("MD5", 8, 26)}')
    print(f'  SHA-256: {cracker.estimate_crack_time("SHA-256", 8, 26)}')
    print(f'  SHA-512: {cracker.estimate_crack_time("SHA-512", 8, 26)}')
    
    print('\nFor 8-character password (all characters, 94 chars):')
    print(f'  MD5:     {cracker.estimate_crack_time("MD5", 8, 94)}')
    print(f'  SHA-256: {cracker.estimate_crack_time("SHA-256", 8, 94)}')
    print(f'  SHA-512: {cracker.estimate_crack_time("SHA-512", 8, 94)}')
    
    print('\n' + '='*60)
    print('RUNNING DICTIONARY ATTACK')
    print('='*60 + '\n')
    
    cracker.dictionary_attack(
        'hashes/test_hashes.txt',
        'dictionaries/mutated_dict.txt',
        'results/crack_results.txt'
    )
