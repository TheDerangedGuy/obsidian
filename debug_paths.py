import os

# Get the root directory of the project
current_dir = os.getcwd()
print(f"1. Working Directory: {current_dir}")

# Expected path for TCS data
expected_path = os.path.join(current_dir, "data", "processed", "TCS.NS_ANALYTICS.csv")
print(f"2. Looking for file at: {expected_path}")

# Check if it exists
if os.path.exists(expected_path):
    print("3. STATUS: FOUND ✅ (The file exists!)")
else:
    print("3. STATUS: MISSING ❌ (The dashboard cannot find this file)")
    
    # Check what IS in the folder
    processed_dir = os.path.join(current_dir, "data", "processed")
    if os.path.exists(processed_dir):
        print(f"4. Contents of data/processed: {os.listdir(processed_dir)}")
    else:
        print("4. CRITICAL: 'data/processed' folder does not exist!")