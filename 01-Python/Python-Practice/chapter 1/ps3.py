import os

def print_directory_contents(path='/'):
    try:
        contents = os.listdir(path)
        for item in contents:
            print(item)
    except Exception as e:
        print(f"Error: {e}")

# Example usage:
print_directory_contents('/')  # You can replace '.' with any directory path
