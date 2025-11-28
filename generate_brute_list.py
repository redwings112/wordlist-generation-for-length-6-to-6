import itertools
import string
import os
import sys

# --- Configuration ---
MIN_LENGTH = 6
MAX_LENGTH = 6  # Since you specified 'aaaaaa' to 'zzzzzz'
OUTPUT_FILENAME = "bruteforce_6_char_lower.txt"
# Only lowercase letters: a-z
CHARSET = string.ascii_lowercase 
# ---------------------

def generate_wordlist():
    """Generates the wordlist and writes it to a file."""
    
    # Calculate the total number of combinations (26^6)
    total_combinations = len(CHARSET) ** MAX_LENGTH
    
    # Safety Check: Warn the user about the size
    if total_combinations > 10**7:
        print(f"⚠️ WARNING: This will generate {total_combinations:,} words.")
        print("    The resulting file will be extremely large (approx. 1.8 GB).")
        input("Press Enter to continue, or Ctrl+C to cancel...")

    print(f"[*] Starting wordlist generation for length {MIN_LENGTH} to {MAX_LENGTH}...")

    # Open the output file for writing
    with open(OUTPUT_FILENAME, 'w') as outfile:
        # Loop through the required lengths (in this case, only length 6)
        for length in range(MIN_LENGTH, MAX_LENGTH + 1):
            
            # Use itertools.product to efficiently generate all combinations
            # The 'repeat' argument specifies the length of the combination
            combinations = itertools.product(CHARSET, repeat=length)
            
            # Write each combination to the file
            for combination in combinations:
                word = ''.join(combination)
                outfile.write(word + '\n')
    
    print(f"\n[+] Generation Complete!")
    print(f"[+] Output saved to: {OUTPUT_FILENAME}")
    
    # Quick check of the file size
    file_size_bytes = os.path.getsize(OUTPUT_FILENAME)
    file_size_gb = file_size_bytes / (1024 * 1024 * 1024)
    print(f"[+] Final File Size: {file_size_gb:.2f} GB ({file_size_bytes:,} bytes)")

if __name__ == "__main__":
    generate_wordlist()
