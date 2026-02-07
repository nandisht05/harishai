import os
import shutil
from typing import List

class FileSystemTools:
    def find_files(self, extension: str, search_path: str = ".") -> List[str]:
        """Finds all files with the given extension in the search path."""
        matches = []
        if not extension.startswith("."):
            extension = "." + extension
            
        print(f"Debug: Searching in {os.path.abspath(search_path)}")
        
        for root, _, files in os.walk(search_path):
            for file in files:
                if file.lower().endswith(extension.lower()):
                    matches.append(os.path.join(root, file))
        return matches

    def move_files(self, extension: str, source_path: str, destination_path: str):
        """Moves all files with the given extension from source to destination."""
        if not os.path.exists(destination_path):
            os.makedirs(destination_path)
            
        files = self.find_files(extension, source_path)
        for file in files:
            filename = os.path.basename(file)
            dest_file = os.path.join(destination_path, filename)
            try:
                shutil.move(file, dest_file)
                print(f"Moved {file} -> {dest_file}")
            except Exception as e:
                print(f"Error moving {file}: {e}")
