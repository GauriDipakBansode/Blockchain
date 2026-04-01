import hashlib
import time

def proof_of_work(data, difficulty, algorithm):
    nonce = 0
    target = '0' * difficulty
    
    start_time = time.time()
    
    while True:
        text = data + str(nonce)
        
        # Select hashing algorithm
        hash_function = hashlib.new(algorithm)
        hash_function.update(text.encode())
        hash_result = hash_function.hexdigest()
        
        if hash_result.startswith(target):
            end_time = time.time()
            return nonce, hash_result, end_time - start_time
        
        nonce += 1


# -------------------------
# Main Program
# -------------------------

data = input("Enter the data/message: ")
difficulty = int(input("Enter difficulty level (e.g., 2,3,4): "))

algorithms = ["md5", "sha1", "sha256", "sha512"]

print("\nStarting comparison...\n")

results = []

for algo in algorithms:
    print(f"Running Proof of Work using {algo.upper()}...")
    nonce, hash_value, time_taken = proof_of_work(data, difficulty, algo)
    
    results.append((algo.upper(), nonce, len(hash_value), time_taken))
    
    print(f"{algo.upper()} Completed!\n")


# -------------------------
# Display Comparison Table
# -------------------------

print("\n========== Comparison Results ==========\n")
print(f"{'Algorithm':<10} {'Nonce Found':<15} {'Hash Length':<15} {'Time Taken (s)':<15}")
print("-" * 60)

for result in results:
    print(f"{result[0]:<10} {result[1]:<15} {result[2]:<15} {result[3]:<15.6f}")
