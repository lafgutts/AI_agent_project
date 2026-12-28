import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        file = os.path.join(abs_working_dir, file_path)
        clean_file = os.path.normpath(file)
    
    
        if os.path.commonpath([abs_working_dir, clean_file]) != abs_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
        if os.path.isdir(clean_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        clean_parent = os.path.dirname(clean_file)
        os.makedirs(clean_parent, exist_ok=True)
        
        with open(clean_file, "w") as f:
            f.write(content)
            
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
        
        
schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes text content to a specified file within the working directory (overwriting if the file exists)",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}
