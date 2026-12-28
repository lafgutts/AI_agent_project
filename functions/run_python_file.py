import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:

    try:
        abs_working_dir = os.path.abspath(working_directory)
        file = os.path.join(abs_working_dir, file_path)
        clean_file = os.path.normpath(file)
    
    
        if os.path.commonpath([abs_working_dir, clean_file]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            
        if not os.path.isfile(clean_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not clean_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
            
        command = ["python", clean_file]
        if args:
            command.extend(args)
        result = subprocess.run(
        command,
        cwd=abs_working_dir,
        timeout=30,
        capture_output=True,
        text=True
        )
        
        output: list[str] = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")
        return "\n".join(output)
        
       
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
        
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}
