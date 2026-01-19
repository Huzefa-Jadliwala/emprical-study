import os
import sys

def combine_files(folder_path, output_file='combined_output.txt', file_extensions=None):
    """
    Iterate through all files in a folder and write their content to one file.
    
    Args:
        folder_path: Path to the folder containing files
        output_file: Name of the output file (default: combined_output.txt)
        file_extensions: List of file extensions to include (e.g., ['.js', '.py', '.txt'])
                        If None, includes all files
    """
    
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist!")
        return
    
    # Open output file in write mode
    with open(output_file, 'w', encoding='utf-8') as outfile:
        outfile.write(f"Combined contents of files from: {folder_path}\n")
        outfile.write("=" * 80 + "\n\n")
        
        # Walk through the directory
        file_count = 0
        for root, dirs, files in os.walk(folder_path):
            for filename in sorted(files):
                # Filter by extension if specified
                if file_extensions:
                    if not any(filename.endswith(ext) for ext in file_extensions):
                        continue
                
                file_path = os.path.join(root, filename)
                relative_path = os.path.relpath(file_path, folder_path)
                
                try:
                    # Read file content
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        content = infile.read()
                    
                    # Write to output file with header
                    outfile.write("\n" + "=" * 80 + "\n")
                    outfile.write(f"FILE: {relative_path}\n")
                    outfile.write("=" * 80 + "\n\n")
                    outfile.write(content)
                    outfile.write("\n\n")
                    
                    file_count += 1
                    print(f"Added: {relative_path}")
                    
                except Exception as e:
                    print(f"Error reading {relative_path}: {str(e)}")
                    outfile.write(f"\n[Error reading file: {str(e)}]\n\n")
        
        outfile.write("\n" + "=" * 80 + "\n")
        outfile.write(f"Total files combined: {file_count}\n")
        outfile.write("=" * 80 + "\n")
    
    print(f"\n✓ Successfully combined {file_count} files into '{output_file}'")


if __name__ == "__main__":
    # Example usage
    
    # Method 1: Hardcode the folder path
    folder_path = "./your_folder_name"  # Change this to your folder path
    output_file = "combined_output.txt"
    
    # Method 2: Accept folder path from command line
    # Usage: python script.py /path/to/folder
    if len(sys.argv) > 1:
        folder_path = sys.argv[1]
    
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    
    # Optional: Specify file extensions to include
    # Example: only .js, .jsx, .ts, .tsx files
    extensions = ['.js', '.jsx', '.ts', '.tsx', '.json',".md"]
    
    # Set to None to include all files
    # extensions = None
    
    combine_files(folder_path, output_file, extensions)
    
    print(f"\nYou can now copy the contents of '{output_file}' and share it!")